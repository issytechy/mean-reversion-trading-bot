import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path


def create_equity_chart():
    """Generate a professional equity curve comparison chart."""

    file_path = Path("reports/benchmark_equity_curves.csv")

    equity = pd.read_csv(file_path, index_col=0, parse_dates=True)

    plt.figure(figsize=(14, 7))

    for column in equity.columns:
        plt.plot(
            equity.index,
            equity[column],
            label=column,
            linewidth=2,
        )

    plt.title(
        "Issy Techy | Algorithmic Trading Benchmark",
        fontsize=16,
        fontweight="bold",
    )

    plt.xlabel("Date")
    plt.ylabel("Portfolio Growth (Starting Value = 1.0)")

    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    output_path = Path("reports/equity_curve_comparison.png")

    plt.savefig(output_path, dpi=300)
    plt.close()

    print(f"Equity chart saved to: {output_path}")


if __name__ == "__main__":
    create_equity_chart()