"""Tests for portfolio metrics."""

import json


from src.metrics import (
    calculate_sharpe_ratio,
    calculate_max_drawdown,
    calculate_volatility,
    calculate_total_return,
    calculate_summary_stats,
    export_to_json,
    export_to_csv,
)


class TestCalculateTotalReturn:
    """Tests for total return calculation."""

    def test_simple_profit(self):
        """Test with simple profit scenario."""
        trades = [
            {"symbol": "AAPL", "pnl": 100},
            {"symbol": "AAPL", "pnl": 50},
        ]
        result = calculate_total_return(trades)
        assert result == 150

    def test_simple_loss(self):
        """Test with loss scenario."""
        trades = [
            {"symbol": "AAPL", "pnl": -100},
            {"symbol": "AAPL", "pnl": -50},
        ]
        result = calculate_total_return(trades)
        assert result == -150

    def test_empty_trades(self):
        """Test with empty trades list."""
        result = calculate_total_return([])
        assert result == 0


class TestCalculateVolatility:
    """Tests for volatility calculation."""

    def test_high_volatility(self):
        """Test with high volatility returns."""
        returns = [0.1, -0.1, 0.1, -0.1, 0.1]
        result = calculate_volatility(returns)
        assert result > 0

    def test_low_volatility(self):
        """Test with low volatility returns."""
        returns = [0.01, -0.01, 0.01, -0.01, 0.01]
        result = calculate_volatility(returns)
        assert result < calculate_volatility([0.1, -0.1, 0.1, -0.1, 0.1])

    def test_empty_returns(self):
        """Test with empty returns."""
        result = calculate_volatility([])
        assert result == 0


class TestCalculateMaxDrawdown:
    """Tests for max drawdown calculation."""

    def test_positive_trend(self):
        """Test with consistently positive equity."""
        equity = [100, 110, 120, 130, 140]
        result = calculate_max_drawdown(equity)
        assert result == 0

    def test_negative_trend(self):
        """Test with declining equity."""
        equity = [100, 90, 80, 70, 60]
        result = calculate_max_drawdown(equity)
        assert result > 0

    def test_peaks_and_valleys(self):
        """Test with peaks and valleys."""
        equity = [100, 120, 90, 110, 80]
        result = calculate_max_drawdown(equity)
        assert result > 0


class TestCalculateSharpeRatio:
    """Tests for Sharpe ratio calculation."""

    def test_positive_sharpe(self):
        """Test with positive returns."""
        returns = [0.02, 0.03, 0.01, 0.02, 0.03]
        result = calculate_sharpe_ratio(returns)
        assert result > 0

    def test_negative_sharpe(self):
        """Test with negative returns."""
        returns = [-0.02, -0.03, -0.01, -0.02, -0.03]
        result = calculate_sharpe_ratio(returns)
        assert result < 0

    def test_zero_volatility(self):
        """Test with zero volatility."""
        returns = [0.01, 0.01, 0.01]
        result = calculate_sharpe_ratio(returns)
        assert result == 0


class TestCalculateSummaryStats:
    """Tests for summary statistics."""

    def test_full_stats(self):
        """Test calculating all summary statistics."""
        trades = [
            {"symbol": "AAPL", "pnl": 100},
            {"symbol": "AAPL", "pnl": -50},
            {"symbol": "AAPL", "pnl": 75},
            {"symbol": "AAPL", "pnl": -25},
            {"symbol": "AAPL", "pnl": 50},
        ]
        result = calculate_summary_stats(trades)
        assert "total_pnl" in result
        assert "num_trades" in result
        assert "win_rate" in result
        assert "avg_pnl" in result
        assert result["total_pnl"] == 150
        assert result["num_trades"] == 5

    def test_empty_stats(self):
        """Test with no trades."""
        result = calculate_summary_stats([])
        assert result["num_trades"] == 0
        assert result["total_pnl"] == 0


class TestExportToJson:
    """Tests for JSON export."""

    def test_export_basic(self, tmp_path):
        """Test basic JSON export."""
        data = {"total_pnl": 100, "num_trades": 5}
        output_path = tmp_path / "output.json"
        export_to_json(data, str(output_path))
        assert output_path.exists()
        with open(output_path) as f:
            loaded = json.load(f)
        assert loaded["total_pnl"] == 100


class TestExportToCsv:
    """Tests for CSV export."""

    def test_export_basic(self, tmp_path):
        """Test basic CSV export."""
        trades = [
            {"symbol": "AAPL", "pnl": 100},
            {"symbol": "AAPL", "pnl": -50},
        ]
        output_path = tmp_path / "output.csv"
        export_to_csv(trades, str(output_path))
        assert output_path.exists()
        content = output_path.read_text()
        assert "symbol" in content
        assert "pnl" in content
