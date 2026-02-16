"""Portfolio metrics calculations."""

import csv
import json
import math
from typing import Any


def calculate_total_return(trades: list[dict[str, Any]]) -> float:
    """Calculate total PnL from trades."""
    return sum(trade.get("pnl", 0) for trade in trades)


def calculate_volatility(returns: list[float]) -> float:
    """Calculate volatility (standard deviation of returns)."""
    if not returns:
        return 0.0
    n = len(returns)
    if n < 2:
        return 0.0
    mean = sum(returns) / n
    variance = sum((r - mean) ** 2 for r in returns) / (n - 1)
    return math.sqrt(variance)


def calculate_max_drawdown(equity: list[float]) -> float:
    """Calculate maximum drawdown as a positive percentage."""
    if not equity:
        return 0.0
    max_dd = 0.0
    peak = equity[0]
    for value in equity:
        if value > peak:
            peak = value
        dd = (peak - value) / peak if peak > 0 else 0
        if dd > max_dd:
            max_dd = dd
    return max_dd


def calculate_sharpe_ratio(returns: list[float], risk_free_rate: float = 0.0) -> float:
    """Calculate Sharpe ratio."""
    if not returns or len(returns) < 2:
        return 0.0
    volatility = calculate_volatility(returns)
    if volatility == 0:
        return 0.0
    mean_return = sum(returns) / len(returns)
    return (mean_return - risk_free_rate) / volatility


def calculate_summary_stats(trades: list[dict[str, Any]]) -> dict[str, Any]:
    """Calculate summary statistics for trades."""
    if not trades:
        return {
            "total_pnl": 0,
            "num_trades": 0,
            "win_rate": 0.0,
            "avg_pnl": 0.0,
        }

    total_pnl = calculate_total_return(trades)
    num_trades = len(trades)
    winning_trades = sum(1 for t in trades if t.get("pnl", 0) > 0)
    win_rate = winning_trades / num_trades if num_trades > 0 else 0.0
    avg_pnl = total_pnl / num_trades if num_trades > 0 else 0.0

    return {
        "total_pnl": total_pnl,
        "num_trades": num_trades,
        "win_rate": win_rate,
        "avg_pnl": avg_pnl,
    }


def export_to_json(data: dict[str, Any], filepath: str) -> None:
    """Export data to JSON file."""
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


def export_to_csv(data: list[dict[str, Any]], filepath: str) -> None:
    """Export list of records to CSV file."""
    if not data:
        return
    fieldnames = list(data[0].keys())
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
