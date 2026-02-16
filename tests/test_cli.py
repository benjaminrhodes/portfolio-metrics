"""Tests for CLI interface."""



from src.cli import main


class TestCLI:
    """Tests for CLI."""

    def test_basic_metrics(self, tmp_path):
        """Test basic metrics calculation."""
        trades_file = tmp_path / "trades.json"
        trades_file.write_text('[{"symbol": "AAPL", "pnl": 100}, {"symbol": "AAPL", "pnl": -50}]')

        result = main([str(trades_file)])
        assert result == 0

    def test_verbose_output(self, tmp_path):
        """Test verbose output."""
        trades_file = tmp_path / "trades.json"
        trades_file.write_text('[{"symbol": "AAPL", "pnl": 100}]')

        result = main([str(trades_file), "-v"])
        assert result == 0

    def test_export_json(self, tmp_path):
        """Test JSON export."""
        trades_file = tmp_path / "trades.json"
        trades_file.write_text('[{"symbol": "AAPL", "pnl": 100}]')
        output_file = tmp_path / "output.json"

        result = main([str(trades_file), "-o", str(output_file)])
        assert result == 0
        assert output_file.exists()

    def test_export_csv(self, tmp_path):
        """Test CSV export."""
        trades_file = tmp_path / "trades.json"
        trades_file.write_text('[{"symbol": "AAPL", "pnl": 100}]')
        output_file = tmp_path / "output.csv"

        result = main([str(trades_file), "-o", str(output_file)])
        assert result == 0
        assert output_file.exists()

    def test_file_not_found(self):
        """Test handling of missing input file."""
        result = main(["nonexistent.json"])
        assert result == 1

    def test_invalid_json(self, tmp_path):
        """Test handling of invalid JSON."""
        bad_file = tmp_path / "bad.json"
        bad_file.write_text("not valid json")

        result = main([str(bad_file)])
        assert result == 1
