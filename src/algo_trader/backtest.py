import numpy as np
import pandas as pd

def run_backtest(
    close: pd.Series,
    position: pd.Series,
    commission_bps: float = 5.0,
    slippage_bps: float = 5.0,
    periods_per_year: int = 252,
) -> tuple[pd.DataFrame, dict]:
    """Backtest a single instrument with next-bar positions and turnover costs."""
    if commission_bps < 0 or slippage_bps < 0:
        raise ValueError("Trading costs cannot be negative.")
    if not close.index.equals(position.index):
        raise ValueError("close and position indexes must match.")

    asset_returns = close.pct_change().fillna(0.0)
    held_position = position.astype(float)
    turnover = held_position.diff().abs()
    if len(turnover):
        turnover.iloc[0] = abs(held_position.iloc[0])

    cost_rate = (commission_bps + slippage_bps) / 10_000.0
    gross_returns = held_position * asset_returns
    costs = turnover.fillna(0.0) * cost_rate
    net_returns = gross_returns - costs
    equity = (1.0 + net_returns).cumprod()
    drawdown = equity / equity.cummax() - 1.0

    results = pd.DataFrame({
        "close": close,
        "position": held_position,
        "asset_return": asset_returns,
        "turnover": turnover.fillna(0.0),
        "gross_return": gross_returns,
        "trading_cost": costs,
        "net_return": net_returns,
        "equity": equity,
        "drawdown": drawdown,
    })

    n = len(net_returns)
    total_return = float(equity.iloc[-1] - 1.0) if n else 0.0
    years = n / periods_per_year if periods_per_year else 0
    cagr = float(equity.iloc[-1] ** (1 / years) - 1) if years > 0 and equity.iloc[-1] > 0 else float("nan")
    volatility = float(net_returns.std(ddof=1) * np.sqrt(periods_per_year)) if n > 1 else 0.0
    daily_std = net_returns.std(ddof=1)
    sharpe = float(net_returns.mean() / daily_std * np.sqrt(periods_per_year)) if n > 1 and daily_std > 0 else float("nan")

    metrics = {
        "total_return": total_return,
        "cagr": cagr,
        "annualized_volatility": volatility,
        "sharpe_ratio": sharpe,
        "max_drawdown": float(drawdown.min()) if n else 0.0,
        "position_changes": int((turnover.fillna(0) > 0).sum()),
        "observations": int(n),
    }
    return results, metrics
