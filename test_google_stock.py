import unittest
from unittest.mock import patch, MagicMock
import io
import contextlib
import sys
import pandas as pd

# Import functions to test
import get_google_stock

class TestGoogleStock(unittest.TestCase):

    @patch('get_google_stock.yf.Ticker')
    def test_get_stock_price_success(self, mock_ticker):
        # Setup mock data frame for successful history retrieval using an actual DataFrame
        mock_df = pd.DataFrame({"Close": [150.00]})

        mock_ticker_instance = MagicMock()
        mock_ticker_instance.history.return_value = mock_df
        mock_ticker.return_value = mock_ticker_instance

        price = get_google_stock.get_stock_price("GOOG")
        self.assertEqual(price, 150.00)
        mock_ticker.assert_called_with("GOOG")
        mock_ticker_instance.history.assert_called_with(period="1d")

    @patch('get_google_stock.yf.Ticker')
    def test_get_stock_price_empty_data(self, mock_ticker):
        # Setup mock empty DataFrame
        mock_df = pd.DataFrame()

        mock_ticker_instance = MagicMock()
        mock_ticker_instance.history.return_value = mock_df
        mock_ticker.return_value = mock_ticker_instance

        price = get_google_stock.get_stock_price("GOOG")
        self.assertIsNone(price)

    @patch('get_google_stock.yf.Ticker')
    def test_get_stock_price_exception(self, mock_ticker):
        # Setup mock that raises an exception
        mock_ticker.side_effect = Exception("API Error")

        price = get_google_stock.get_stock_price("GOOG")
        self.assertIsNone(price)

    @patch('get_google_stock.get_stock_price')
    def test_main_both_success(self, mock_get_price):
        # Return prices for both
        mock_get_price.side_effect = lambda ticker: 100.0 if ticker == "GOOG" else 105.0

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            get_google_stock.main()

        output = f.getvalue()

        # Verify border width (exactly 30 chars per line)
        lines = output.strip().split('\n')
        for line in lines:
            self.assertEqual(len(line), 30)

        self.assertIn("GOOG: $100.00", output)
        self.assertIn("GOOGL: $105.00", output)

    @patch('get_google_stock.get_stock_price')
    def test_main_partial_failure(self, mock_get_price):
        # One ticker fails, one succeeds
        mock_get_price.side_effect = lambda ticker: 100.0 if ticker == "GOOG" else None

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            get_google_stock.main()

        output = f.getvalue()

        lines = output.strip().split('\n')
        for line in lines:
            self.assertEqual(len(line), 30)

        self.assertIn("GOOG: $100.00", output)
        self.assertIn("GOOGL: Error", output)

    @patch('get_google_stock.get_stock_price')
    def test_main_total_failure(self, mock_get_price):
        # Both fail
        mock_get_price.return_value = None

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            with self.assertRaises(SystemExit) as cm:
                get_google_stock.main()

        # Check exit code
        self.assertEqual(cm.exception.code, 1)

        output = f.getvalue()
        lines = output.strip().split('\n')
        for line in lines:
            self.assertEqual(len(line), 30)

        self.assertIn("GOOG: Error", output)
        self.assertIn("GOOGL: Error", output)

if __name__ == '__main__':
    unittest.main()
