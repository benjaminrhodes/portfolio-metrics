# Portfolio Metrics Reporter

Generate portfolio statistics

## Features

- Calculate metrics across all portfolio tools
- Summary statistics (total PnL, win rate, average PnL)
- Advanced metrics (Sharpe ratio, max drawdown, volatility)
- Export to JSON/CSV
- CLI interface

## Usage

```bash
# Basic usage - calculate metrics from trades
python -m src.cli trades.json

# Verbose output
python -m src.cli trades.json -v

# Export to JSON
python -m src.cli trades.json -o output.json

# Export to CSV
python -m src.cli trades.json -o output.csv --format csv
```

## Input Format

```json
[
  {"symbol": "AAPL", "pnl": 100},
  {"symbol": "AAPL", "pnl": -50},
  {"symbol": "GOOG", "pnl": 75}
]
```

## Testing

```bash
pytest tests/ -v
```

## Security

- Uses synthetic/test data only
- No real credentials or production systems

## License

MIT
