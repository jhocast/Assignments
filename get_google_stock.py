import yfinance as yf
import sys
import contextlib
import os

def get_stock_price(ticker):
    try:
        with open(os.devnull, 'w') as fnull:
            with contextlib.redirect_stdout(fnull), contextlib.redirect_stderr(fnull):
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

    print("*" * 30)
    print(f"*     STOCK PRICE ALERT      *")
    print("*" * 30)

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price
            output = f"{ticker}: ${price:.2f}"
        else:
            output = f"{ticker}: ERROR"
        print(f"* {output:<26} *")

    print("*" * 30)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
