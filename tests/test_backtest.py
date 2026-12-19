import pandas as pd
from algo_trader.backtest import run_backtest

def test_flat_position_has_no_strategy_return():
    idx = pd.date_range("2024-01-01", periods=4, freq="D")
    close = pd.Series([100, 110, 99, 108], index=idx, dtype=float)
    position = pd.Series([0, 0, 0, 0], index=idx)
    results, metrics = run_backtest(close, position)
    assert abs(metrics["total_return"]) < 1e-12
    assert results["trading_cost"].sum() == 0

def test_costs_reduce_returns():
    idx = pd.date_range("2024-01-01", periods=3, freq="D")
    close = pd.Series([100, 110, 121], index=idx, dtype=float)
    position = pd.Series([1, 1, 1], index=idx)
    results, _ = run_backtest(close, position, commission_bps=10, slippage_bps=10)
    assert results["trading_cost"].sum() > 0
