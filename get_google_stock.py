import yfinance as yf
import sys
import contextlib
import os

def get_stock_price(ticker):
    try:
        with open(os.devnull, 'w') as devnull:
            with contextlib.redirect_stdout(devnull), contextlib.redirect_stderr(devnull):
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
    for ticker in tickers:
        price = get_stock_price(ticker)
        results[ticker] = price

    border_char = "="
    border_width = 30
    content_width = border_width - 2  # 28

    print(border_char * border_width)
    print(f"|{'STOCK PRICE ALERT'.center(content_width)}|")
    print(border_char * border_width)

    for ticker in tickers:
        price = results[ticker]
        if price is not None:
            text = f"{ticker}: ${price:.2f}"
        else:
            text = f"{ticker}: Error"
        print(f"| {text.ljust(content_width - 2)} |")

    print(border_char * border_width)

    # If no stock prices can be successfully retrieved, return exit code 1
    if all(price is None for price in results.values()):
        sys.exit(1)

if __name__ == "__main__":
    main()
