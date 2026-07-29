import yfinance as yf
import sys
import contextlib
import io

def get_stock_price(ticker):
    f = io.StringIO()
    try:
        with contextlib.redirect_stdout(f), contextlib.redirect_stderr(f):
            stock = yf.Ticker(ticker)
            # Fetching the most recent closing price
            data = stock.history(period="1d")
        if data is None or data.empty:
            return None
        price = data["Close"].iloc[-1]
        return price
    except Exception:
        return None

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}
    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price

    border = "=" * 30
    print(border)
    print("STOCK PRICE ALERT".center(30))
    print(border)
    for ticker in tickers:
        if ticker in results:
            print(f"{ticker}: ${results[ticker]:.2f}")
        else:
            print(f"{ticker}: Error retrieving price")
    print(border)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
