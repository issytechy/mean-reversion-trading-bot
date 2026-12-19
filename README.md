# Issy Techy | Algorithmic Trading Research Lab

A Python-based algorithmic trading research project focused on quantitative strategy development, historical backtesting, risk analysis, parameter optimization, and performance evaluation.

The project demonstrates a research-oriented approach to building, testing, and evaluating systematic trading strategies using historical market data.

> **Disclaimer:** This is an educational and research project. It does not connect to a broker or execute live trades. Backtest results are historical simulations and do not guarantee future performance.

## Key Features

- **Quantitative Strategy Development:** Moving-average mean-reversion strategy using rolling z-scores.
- **Trading Modes:** Long-only and long-short strategy configurations.
- **Historical Backtesting:** Portfolio performance simulation using historical price data.
- **Transaction Costs:** Configurable commission and slippage assumptions.
- **Parameter Optimization:** Systematic testing of different strategy configurations.
- **Walk-Forward Analysis:** Evaluation of parameter selection across sequential training and testing windows.
- **Risk Analysis:** Drawdown, volatility, and risk-adjusted performance evaluation.
- **Benchmark Comparison:** Comparison of strategy performance against a buy-and-hold benchmark.
- **Performance Reporting:** Equity curves, CSV reports, and performance metrics.
- **Automated Testing:** Unit tests for strategy signals and backtesting calculations.

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Pytest
- Git and GitHub

## Project Architecture

```text
issytechy-algo-trading-starter/
│
├── data/
│   ├── AAPL_prices.csv
│   └── sample_synthetic_prices.csv
│
├── src/
│   └── algo_trader/
│       ├── backtest.py
│       ├── benchmark.py
│       ├── cli.py
│       ├── data.py
│       ├── optimizer.py
│       ├── risk_analysis.py
│       ├── stop_loss.py
│       ├── strategy.py
│       ├── strategy_comparison.py
│       ├── visualize.py
│       └── walk_forward.py
│
├── tests/
│   ├── test_backtest.py
│   └── test_strategy.py
│
├── optimizer.py
├── compare_stop_loss.py
├── requirements.txt
└── README.md
```

## Strategy Methodology

The baseline strategy uses a rolling mean and standard deviation to calculate a price z-score.

```python
z_score = (close - rolling_mean) / rolling_std
```

The trading logic:

- Enter a long position when the z-score falls below the negative entry threshold.
- Exit the long position when the z-score recovers above the exit threshold.
- In long-short mode, enter short positions when the z-score exceeds the positive entry threshold.
- Delay position signals by one bar to avoid using a close-derived signal on the same observation.

The backtester uses close-to-close returns and configurable transaction costs. This is a simplified execution model, not a simulation of actual broker fills.

## Installation

Clone the repository:

```bash
git clone https://github.com/issytechy/mean-reversion-trading-bot.git
cd mean-reversion-trading-bot
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bat
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Set the package path in Windows Command Prompt:

```bat
set PYTHONPATH=src
```

Run the backtest:

```bat
python -m algo_trader.cli --data data/sample_synthetic_prices.csv
```

Run automated tests:

```bat
python -m pytest -v
```

## Example Configuration

```bash
python -m algo_trader.cli ^
  --data data/sample_synthetic_prices.csv ^
  --mode long_short ^
  --lookback 20 ^
  --entry-z 1.5 ^
  --exit-z 0.25 ^
  --commission-bps 5 ^
  --slippage-bps 5
```

## Performance Metrics

The backtesting engine calculates:

| Metric | Description |
|---|---|
| Total Return | Overall simulated portfolio return |
| CAGR | Compound annual growth rate |
| Annualized Volatility | Annualized return variability |
| Sharpe Ratio | Risk-adjusted performance |
| Maximum Drawdown | Largest peak-to-trough decline |
| Position Changes | Number of position transitions |

A zero risk-free rate is assumed for the Sharpe ratio.

## Research and Validation

The project includes tools for:

- Comparing different strategy configurations.
- Evaluating parameter combinations.
- Performing sequential walk-forward testing.
- Comparing strategy performance with a benchmark.
- Investigating risk and drawdown characteristics.
- Testing alternative stop-loss configurations.

Parameter optimization can introduce overfitting. In-sample results should not be treated as evidence of future profitability. Out-of-sample testing and realistic execution assumptions are essential.

## Future Development

- Multi-asset portfolio construction.
- Improved execution and slippage modelling.
- Advanced volatility-based risk management.
- Expanded automated testing and continuous integration.
- Interactive quantitative research dashboard.
- Broker-independent paper-trading simulation.

## Author

**Issy Techy**

Software Developer | Algorithmic Trading Research | Python

GitHub: https://github.com/issytechy

