import yfinance as yf
import sys
import contextlib
import io

def get_stock_price(ticker):
    f = io.StringIO()
    with contextlib.redirect_stdout(f), contextlib.redirect_stderr(f):
        try:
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

    border = "=" * 30
    print(border)
    print("STOCK PRICE ALERT".center(30))
    print(border)

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price
            print(f"{ticker}: ${price:.2f}".center(30))
        else:
            print(f"{ticker}: Error".center(30))

    print(border)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
