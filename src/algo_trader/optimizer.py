
from itertools import product

import pandas as pd

from .backtest import run_backtest
from .strategy import mean_reversion_positions


def optimize_strategy(
    close: pd.Series,
    lookbacks=(10, 15, 20, 30, 40),
    entry_thresholds=(1.0, 1.5, 2.0, 2.5),
    exit_thresholds=(0.0, 0.25, 0.5),
):
    """Test mean-reversion parameter combinations."""

    results = []

    for lookback, entry_z, exit_z in product(
        lookbacks,
        entry_thresholds,
        exit_thresholds,
    ):
        if entry_z <= exit_z:
            continue

        signals = mean_reversion_positions(
            close=close,
            lookback=lookback,
            entry_z=entry_z,
            exit_z=exit_z,
            mode="long_only",
        )

        _, metrics = run_backtest(
            close=close,
            position=signals["position"],
        )

        results.append({
            "lookback": lookback,
            "entry_z": entry_z,
            "exit_z": exit_z,
            **metrics,
        })

    leaderboard = pd.DataFrame(results)

    if leaderboard.empty:
        raise ValueError("No valid parameter combinations.")

    return leaderboard.sort_values(
        by="sharpe_ratio",
        ascending=False,
        na_position="last",
    ).reset_index(drop=True)
