import pandas as pd

from .backtest import run_backtest
from .strategy import mean_reversion_positions


def compare_strategies(close: pd.Series):
    """Compare long-only and long-short mean-reversion strategies."""

    configurations = [
        {
            "strategy": "Long Only",
            "mode": "long_only",
        },
        {
            "strategy": "Long Short",
            "mode": "long_short",
        },
    ]

    results = []

    for config in configurations:
        signals = mean_reversion_positions(
            close=close,
            lookback=20,
            entry_z=1.5,
            exit_z=0.25,
            mode=config["mode"],
        )

        _, metrics = run_backtest(
            close=close,
            position=signals["position"],
            commission_bps=5.0,
            slippage_bps=5.0,
        )

        results.append({
            "strategy": config["strategy"],
            **metrics,
        })

    return pd.DataFrame(results)