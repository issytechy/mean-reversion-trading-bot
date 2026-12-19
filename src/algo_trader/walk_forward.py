
import pandas as pd

from .backtest import run_backtest
from .optimizer import optimize_strategy
from .strategy import mean_reversion_positions


def run_walk_forward(
    close: pd.Series,
    train_size: int = 500,
    test_size: int = 126,
):
    """
    Walk-forward optimization.

    Optimize parameters on each training window,
    then evaluate them on the following unseen test window.
    """

    if train_size < 50 or test_size < 1:
        raise ValueError("Invalid training or testing window size.")

    if len(close) <= train_size + test_size:
        raise ValueError("Not enough data for walk-forward testing.")

    results = []
    start = 0
    fold = 1

    while start + train_size + test_size <= len(close):
        train = close.iloc[start:start + train_size]
        test_start = start + train_size
        test = close.iloc[test_start:test_start + test_size]

        best = optimize_strategy(train).iloc[0]

        # Include training history to warm up the indicators.
        history = close.iloc[:test_start + len(test)]
        signals = mean_reversion_positions(
            close=history,
            lookback=int(best["lookback"]),
            entry_z=float(best["entry_z"]),
            exit_z=float(best["exit_z"]),
            mode="long_only",
        )

        test_signals = signals["position"].reindex(test.index)

        _, metrics = run_backtest(
            close=test,
            position=test_signals,
        )

        results.append({
            "fold": fold,
            "train_start": train.index[0],
            "train_end": train.index[-1],
            "test_start": test.index[0],
            "test_end": test.index[-1],
            "lookback": int(best["lookback"]),
            "entry_z": float(best["entry_z"]),
            "exit_z": float(best["exit_z"]),
            **metrics,
        })

        start += test_size
        fold += 1

    return pd.DataFrame(results)
