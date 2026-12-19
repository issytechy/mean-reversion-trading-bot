import pandas as pd

from .backtest import run_backtest
from .strategy import mean_reversion_positions


def run_benchmark(close: pd.Series):
    """Compare trading strategies against buy-and-hold."""

    strategies = {}

    # Buy and hold benchmark
    buy_hold_position = pd.Series(1, index=close.index)

    buy_hold_results, buy_hold_metrics = run_backtest(
        close=close,
        position=buy_hold_position,
        commission_bps=0,
        slippage_bps=0,
    )

    strategies["Buy and Hold"] = {
        "metrics": buy_hold_metrics,
        "equity": buy_hold_results["equity"],
    }

    # Long-only strategy
    for name, mode in [
        ("Mean Reversion Long Only", "long_only"),
        ("Mean Reversion Long Short", "long_short"),
    ]:
        signals = mean_reversion_positions(
            close=close,
            lookback=20,
            entry_z=1.5,
            exit_z=0.25,
            mode=mode,
        )

        results, metrics = run_backtest(
            close=close,
            position=signals["position"],
            commission_bps=5,
            slippage_bps=5,
        )

        strategies[name] = {
            "metrics": metrics,
            "equity": results["equity"],
        }

    # Create comparison table
    comparison = pd.DataFrame({
        name: data["metrics"]
        for name, data in strategies.items()
    }).T

    # Create equity curve table
    equity_curves = pd.DataFrame({
        name: data["equity"]
        for name, data in strategies.items()
    })

    return comparison, equity_curves