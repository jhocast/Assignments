import yfinance as yf
import sys
import contextlib
import os

def get_stock_price(ticker):
    # Suppress yfinance internal logs to maintain clean output
    with open(os.devnull, 'w') as devnull:
        with contextlib.redirect_stdout(devnull), contextlib.redirect_stderr(devnull):
            try:
                stock = yf.Ticker(ticker)
                data = stock.history(period="1d")
                if data.empty:
                    return None
                return data["Close"].iloc[-1]
            except Exception:
                return None

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}

    width = 30
    border = "=" * width

    print(border)
    print("STOCK PRICE ALERT".center(width))
    print(border)

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price
            print(f"{ticker}: ${price:.2f}".center(width))
        else:
            print(f"{ticker}: ERROR".center(width))

    print(border)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
