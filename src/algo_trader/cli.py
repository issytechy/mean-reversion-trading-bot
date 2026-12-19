import argparse
import json
from pathlib import Path
import matplotlib.pyplot as plt

from .data import load_price_data
from .strategy import mean_reversion_positions
from .backtest import run_backtest

def main():
    parser = argparse.ArgumentParser(description="Mean-reversion research backtester")
    parser.add_argument("--data", required=True, help="CSV with date,close columns")
    parser.add_argument("--mode", choices=["long_only", "long_short"], default="long_only")
    parser.add_argument("--lookback", type=int, default=20)
    parser.add_argument("--entry-z", type=float, default=1.5)
    parser.add_argument("--exit-z", type=float, default=0.25)
    parser.add_argument("--commission-bps", type=float, default=5.0)
    parser.add_argument("--slippage-bps", type=float, default=5.0)
    parser.add_argument("--output", default="reports")
    args = parser.parse_args()

    data = load_price_data(args.data)
    signals = mean_reversion_positions(
        data["close"], args.lookback, args.entry_z, args.exit_z, args.mode
    )
    results, metrics = run_backtest(
        data["close"], signals["position"], args.commission_bps, args.slippage_bps
    )

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    results.to_csv(output / "backtest_results.csv")
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2))

    ax = results["equity"].plot(title="Strategy equity curve", figsize=(10, 5))
    ax.set_ylabel("Growth of $1")
    ax.set_xlabel("Date")
    plt.tight_layout()
    plt.savefig(output / "equity_curve.png", dpi=150)
    print(json.dumps(metrics, indent=2))
    print(f"Saved reports to: {output.resolve()}")

if __name__ == "__main__":
    main()
