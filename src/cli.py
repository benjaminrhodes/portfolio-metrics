"""CLI interface for portfolio metrics."""

import argparse
import json
import sys
from pathlib import Path

from src.metrics import (
    calculate_summary_stats,
    calculate_sharpe_ratio,
    calculate_max_drawdown,
    calculate_volatility,
    export_to_csv,
    export_to_json,
)


def load_trades(filepath: str) -> list[dict]:
    """Load trades from JSON file."""
    with open(filepath) as f:
        return json.load(f)


def main(argv=None):
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="Generate portfolio metrics and statistics")
    parser.add_argument(
        "input",
        help="Input JSON file containing trades",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Output file for metrics (JSON or CSV based on extension)",
    )
    parser.add_argument(
        "--format",
        choices=["json", "csv"],
        default="json",
        help="Output format (default: json)",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Show verbose output",
    )

    args = parser.parse_args(argv)

    try:
        trades = load_trades(args.input)
    except FileNotFoundError:
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in input file: {e}", file=sys.stderr)
        return 1

    stats = calculate_summary_stats(trades)

    returns = [t.get("return", t.get("pnl", 0) / 100) for t in trades]
    equity = []
    running = 100
    for t in trades:
        running += t.get("pnl", 0)
        equity.append(running)

    stats["sharpe_ratio"] = calculate_sharpe_ratio(returns)
    stats["max_drawdown"] = calculate_max_drawdown(equity)
    stats["volatility"] = calculate_volatility(returns)

    if args.verbose:
        print(f"Loaded {stats['num_trades']} trades")
        print(f"Total PnL: ${stats['total_pnl']:.2f}")
        print(f"Win Rate: {stats['win_rate'] * 100:.1f}%")
        print(f"Sharpe Ratio: {stats['sharpe_ratio']:.2f}")
        print(f"Max Drawdown: {stats['max_drawdown'] * 100:.1f}%")
        print(f"Volatility: {stats['volatility']:.4f}")

    if args.output:
        ext = Path(args.output).suffix.lower()
        if ext == ".csv" or args.format == "csv":
            export_to_csv(trades, args.output)
            if args.verbose:
                print(f"Exported trades to CSV: {args.output}")
        else:
            export_to_json(stats, args.output)
            if args.verbose:
                print(f"Exported metrics to JSON: {args.output}")
    elif not args.verbose:
        print(json.dumps(stats, indent=2))

    return 0


if __name__ == "__main__":
    sys.exit(main())
