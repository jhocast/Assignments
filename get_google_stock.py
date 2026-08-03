import yfinance as yf
import sys
import contextlib
import io

def get_stock_price(ticker):
    f_out = io.StringIO()
    f_err = io.StringIO()
    with contextlib.redirect_stdout(f_out), contextlib.redirect_stderr(f_err):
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
    prices = {}

    for ticker in tickers:
        prices[ticker] = get_stock_price(ticker)

    border = "*" * 30
    title = "STOCK PRICE ALERT".center(30)

    print(border)
    print(title)
    print(border)

    success_count = 0
    for ticker in tickers:
        price = prices[ticker]
        if price is not None:
            print(f"{ticker}: ${price:.2f}")
            success_count += 1
        else:
            print(f"{ticker}: Error retrieving price")

    print(border)

    if success_count == 0:
        sys.exit(1)

if __name__ == "__main__":
    main()
