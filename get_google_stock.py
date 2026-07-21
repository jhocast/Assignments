import contextlib
import io
import sys
import yfinance as yf

def get_stock_price(ticker):
    # Suppress internal library error logs using contextlib.redirect_stdout and contextlib.redirect_stderr
    f = io.StringIO()
    with contextlib.redirect_stdout(f), contextlib.redirect_stderr(f):
        try:
            stock = yf.Ticker(ticker)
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
            print(f"{ticker}: ${price:.2f}")
        else:
            print(f"{ticker}: Error")

    print(border)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
