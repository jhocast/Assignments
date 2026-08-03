import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
import get_google_stock
import io

class TestGoogleStock(unittest.TestCase):
    @patch('get_google_stock.yf.Ticker')
    def test_get_stock_price_success(self, mock_ticker):
        mock_history = MagicMock()
        mock_df = pd.DataFrame({"Close": [150.0]})
        mock_history.history.return_value = mock_df
        mock_ticker.return_value = mock_history

        price = get_google_stock.get_stock_price("GOOG")
        self.assertEqual(price, 150.0)

    @patch('get_google_stock.yf.Ticker')
    def test_get_stock_price_empty_data(self, mock_ticker):
        mock_history = MagicMock()
        mock_df = pd.DataFrame()
        mock_history.history.return_value = mock_df
        mock_ticker.return_value = mock_history

        price = get_google_stock.get_stock_price("GOOG")
        self.assertIsNone(price)

    @patch('get_google_stock.yf.Ticker')
    def test_get_stock_price_exception(self, mock_ticker):
        mock_ticker.side_effect = Exception("API error")
        price = get_google_stock.get_stock_price("GOOG")
        self.assertIsNone(price)

    @patch('get_google_stock.get_stock_price')
    @patch('sys.exit')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_main_both_success(self, mock_stdout, mock_exit, mock_get_price):
        mock_get_price.side_effect = lambda ticker: 100.0 if ticker == "GOOG" else 105.0

        get_google_stock.main()

        output = mock_stdout.getvalue()
        expected = (
            "******************************\n"
            "      STOCK PRICE ALERT       \n"
            "******************************\n"
            "GOOG: $100.00\n"
            "GOOGL: $105.00\n"
            "******************************\n"
        )
        self.assertEqual(output, expected)
        mock_exit.assert_not_called()

    @patch('get_google_stock.get_stock_price')
    @patch('sys.exit')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_main_partial_success(self, mock_stdout, mock_exit, mock_get_price):
        mock_get_price.side_effect = lambda ticker: 100.0 if ticker == "GOOG" else None

        get_google_stock.main()

        output = mock_stdout.getvalue()
        expected = (
            "******************************\n"
            "      STOCK PRICE ALERT       \n"
            "******************************\n"
            "GOOG: $100.00\n"
            "GOOGL: Error retrieving price\n"
            "******************************\n"
        )
        self.assertEqual(output, expected)
        mock_exit.assert_not_called()

    @patch('get_google_stock.get_stock_price')
    @patch('sys.exit')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_main_all_fail(self, mock_stdout, mock_exit, mock_get_price):
        mock_get_price.return_value = None

        get_google_stock.main()

        output = mock_stdout.getvalue()
        expected = (
            "******************************\n"
            "      STOCK PRICE ALERT       \n"
            "******************************\n"
            "GOOG: Error retrieving price\n"
            "GOOGL: Error retrieving price\n"
            "******************************\n"
        )
        self.assertEqual(output, expected)
        mock_exit.assert_called_once_with(1)

if __name__ == '__main__':
    unittest.main()
