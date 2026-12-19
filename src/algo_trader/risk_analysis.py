import numpy as np
import pandas as pd


def analyze_risk(
    close: pd.Series,
    position: pd.Series,
    commission_bps: float = 5.0,
    slippage_bps: float = 5.0,
):
    """Calculate risk and trading consistency metrics."""

    if not close.index.equals(position.index):
        raise ValueError("close and position indexes must match.")

    if close.empty:
        raise ValueError("Price data cannot be empty.")

    if commission_bps < 0 or slippage_bps < 0:
        raise ValueError("Trading costs cannot be negative.")

    asset_returns = close.pct_change().fillna(0.0)
    held_position = position.astype(float)

    turnover = held_position.diff().abs()

    if len(turnover):
        turnover.iloc[0] = abs(held_position.iloc[0])

    cost_rate = (commission_bps + slippage_bps) / 10000

    net_returns = (
        held_position * asset_returns
        - turnover.fillna(0.0) * cost_rate
    )

    equity = (1 + net_returns).cumprod()
    drawdown = equity / equity.cummax() - 1

    winning_days = int((net_returns > 0).sum())
    losing_days = int((net_returns < 0).sum())
    flat_days = int((net_returns == 0).sum())

    total_days = len(net_returns)

    metrics = {
        "total_return": float(equity.iloc[-1] - 1),
        "max_drawdown": float(drawdown.min()),
        "winning_days": winning_days,
        "losing_days": losing_days,
        "flat_days": flat_days,
        "win_day_percentage": (
            winning_days / total_days * 100
            if total_days else 0
        ),
        "market_exposure_percentage": (
            (held_position != 0).mean() * 100
        ),
        "average_daily_return": float(net_returns.mean()),
        "daily_return_std": float(net_returns.std()),
        "best_day": float(net_returns.max()),
        "worst_day": float(net_returns.min()),
        "position_changes": int((turnover > 0).sum()),
    }

    return metrics