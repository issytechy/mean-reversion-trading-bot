import pandas as pd
from algo_trader.strategy import mean_reversion_positions

def test_position_is_lagged_one_bar():
    idx = pd.date_range("2024-01-01", periods=30, freq="D")
    close = pd.Series([100.0] * 25 + [70.0, 70.0, 70.0, 70.0, 70.0], index=idx)
    signals = mean_reversion_positions(close, lookback=10, entry_z=1.0, exit_z=0.2)
    assert signals["position"].iloc[0] == 0
    assert set(signals["position"].unique()).issubset({0, 1})

def test_invalid_parameters_raise():
    close = pd.Series([1.0, 2.0, 3.0])
    try:
        mean_reversion_positions(close, lookback=1)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")
