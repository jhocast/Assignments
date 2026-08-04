import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Ensure we can import get_google_stock
import get_google_stock

class TestGoogleStockAlert(unittest.TestCase):
    @patch('get_google_stock.yf.Ticker')
    def test_get_stock_price_success(self, mock_ticker):
        # Set up mock Ticker and history
        mock_instance = MagicMock()
        mock_history = MagicMock()
        mock_history.empty = False
        mock_history.__getitem__.return_value.iloc = [-1]

        import pandas as pd
        mock_df = pd.DataFrame({"Close": [150.25]})
        mock_instance.history.return_value = mock_df
        mock_ticker.return_value = mock_instance

        price = get_google_stock.get_stock_price("GOOG")
        self.assertEqual(price, 150.25)

    @patch('get_google_stock.yf.Ticker')
    def test_get_stock_price_empty_data(self, mock_ticker):
        mock_instance = MagicMock()
        import pandas as pd
        mock_instance.history.return_value = pd.DataFrame()
        mock_ticker.return_value = mock_instance

        price = get_google_stock.get_stock_price("GOOG")
        self.assertIsNone(price)

    @patch('get_google_stock.yf.Ticker')
    def test_get_stock_price_exception(self, mock_ticker):
        mock_ticker.side_effect = Exception("API Error")
        price = get_google_stock.get_stock_price("GOOG")
        self.assertIsNone(price)

    @patch('get_google_stock.get_stock_price')
    def test_main_both_success(self, mock_get_price):
        mock_get_price.side_effect = lambda ticker: 120.50 if ticker == "GOOG" else 122.10

        # Capture stdout
        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            get_google_stock.main()

        output = f.getvalue()
        lines = output.strip().split("\n")
        self.assertEqual(len(lines), 6)
        for line in lines:
            self.assertEqual(len(line), 30)

        self.assertIn("GOOG", output)
        self.assertIn("$120.50", output)
        self.assertIn("GOOGL", output)
        self.assertIn("$122.10", output)

    @patch('get_google_stock.get_stock_price')
    def test_main_partial_failure(self, mock_get_price):
        mock_get_price.side_effect = lambda ticker: 120.50 if ticker == "GOOG" else None

        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            get_google_stock.main()

        output = f.getvalue()
        lines = output.strip().split("\n")
        self.assertEqual(len(lines), 6)
        for line in lines:
            self.assertEqual(len(line), 30)

        self.assertIn("GOOG", output)
        self.assertIn("$120.50", output)
        self.assertIn("GOOGL", output)
        self.assertIn("Error", output)

    @patch('get_google_stock.get_stock_price')
    def test_main_total_failure_exits(self, mock_get_price):
        mock_get_price.return_value = None

        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            with self.assertRaises(SystemExit) as cm:
                get_google_stock.main()

        self.assertEqual(cm.exception.code, 1)

if __name__ == "__main__":
    unittest.main()
