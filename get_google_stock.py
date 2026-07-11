import yfinance as yf
import sys
import contextlib
import os

def get_stock_price(ticker):
    try:
        # Redirect stdout and stderr to null to suppress yfinance internal error logs
        with open(os.devnull, 'w') as fnull:
            with contextlib.redirect_stderr(fnull), contextlib.redirect_stdout(fnull):
                stock = yf.Ticker(ticker)
                # Fetching the most recent closing price
                data = stock.history(period="1d")
                if data.empty:
                    return None
                price = data["Close"].iloc[-1]
                return price
    except Exception:
        return None

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}

    width = 30
    border = "*" * width
    print(border)
    print("STOCK PRICE ALERT".center(width))
    print(border)

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price
            line = f"{ticker}: ${price:.2f}"
            print(line.center(width))
        else:
            line = f"{ticker}: ERROR"
            print(line.center(width))

    print(border)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
