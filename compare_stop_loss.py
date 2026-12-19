import pandas as pd

from algo_trader.strategy import mean_reversion_positions
from algo_trader.backtest import run_backtest
from algo_trader.stop_loss import apply_stop_loss


# Load AAPL historical prices
data = pd.read_csv("data/AAPL_prices.csv", parse_dates=["date"])
close = data.set_index("date")["close"].astype(float)

# Generate the original strategy positions
signals = mean_reversion_positions(close)
original_position = signals["position"]

results = []

# Test baseline and three stop-loss levels
settings = [
    ("No stop-loss", None),
    ("3% stop-loss", 0.03),
    ("5% stop-loss", 0.05),
    ("8% stop-loss", 0.08),
]

for name, stop_pct in settings:

    if stop_pct is None:
        position = original_position
    else:
        position = apply_stop_loss(
            close,
            original_position,
            stop_loss_pct=stop_pct,
        )

    _, metrics = run_backtest(
        close=close,
        position=position,
    )

    results.append({
        "setting": name,
        **metrics,
    })

comparison = pd.DataFrame(results)

print("\nSTOP-LOSS PERFORMANCE COMPARISON\n")
print(comparison.to_string(index=False))

comparison.to_csv(
    "reports/stop_loss_comparison.csv",
    index=False,
)

print("\nSaved: reports/stop_loss_comparison.csv")