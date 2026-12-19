# Issy Techy | Algorithmic Trading Research Lab

A research-first Python algorithmic trading project demonstrating strategy design, historical backtesting, transaction costs, risk controls, and performance reporting.

> **Important:** This repository is an educational research project. It does not connect to a broker or place live trades. The included sample dataset is synthetic and must not be presented as real market history.

## Features

- Moving-average mean-reversion signals using rolling z-scores
- Long/flat or long/short position modes
- Next-bar execution to reduce look-ahead bias
- Commission and slippage assumptions
- Position sizing and gross exposure limits
- Equity curve, drawdown, Sharpe ratio, CAGR and trade statistics
- CSV input with clear validation
- Unit tests for signals and portfolio calculations

## Quick start

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python -m algo_trader.cli --data data/sample_synthetic_prices.csv
pytest
```

If running from the repository root, set the package path first:

```bash
# Windows PowerShell
$env:PYTHONPATH = "src"
# macOS/Linux
export PYTHONPATH=src
```

## Input data format

A CSV file must contain:

- `date`: date or timestamp
- `close`: positive closing price

Use licensed data from a provider you are permitted to use. Do not commit private API keys, account credentials, or data you do not have permission to redistribute.

## Strategy

For each asset, calculate:

`z_score = (close - rolling_mean) / rolling_std`

- Enter long when z-score is below the negative entry threshold.
- Exit when z-score returns above the exit threshold.
- In long/short mode, enter short when z-score exceeds the positive entry threshold.
- Signals are shifted one bar so a close-derived signal is not filled at that same close.

This is a simple baseline, not a claim of predictive edge. Parameter tuning can overfit. Validate on out-of-sample periods and include realistic costs.

## Example

```bash
PYTHONPATH=src python -m algo_trader.cli \
  --data data/sample_synthetic_prices.csv \
  --mode long_short \
  --lookback 20 \
  --entry-z 1.5 \
  --exit-z 0.25 \
  --commission-bps 5 \
  --slippage-bps 5
```

## Metrics

- Total return
- Annualized return (CAGR)
- Annualized volatility
- Sharpe ratio (zero risk-free rate assumption)
- Maximum drawdown
- Number of position changes

Metrics are descriptive, not guarantees of future performance.

## Roadmap

1. Add walk-forward validation and parameter stability analysis.
2. Add portfolio support for multiple symbols.
3. Add benchmark comparison.
4. Add paper-trading adapter behind an explicit safety boundary.
5. Add CI, type checking, and richer reporting.

## Project structure

```text
src/algo_trader/
  backtest.py   # portfolio accounting and performance metrics
  cli.py        # command-line interface
  data.py       # CSV loading and validation
  strategy.py   # mean-reversion signals
tests/
  test_strategy.py
  test_backtest.py
data/
  sample_synthetic_prices.csv
```

## Author

**Issy Techy** — Software Developer | Algorithmic Trading Systems

GitHub: add your profile URL here.
