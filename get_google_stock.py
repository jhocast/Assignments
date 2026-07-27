import yfinance as yf
import sys
import contextlib
import io

def get_stock_price(ticker):
    # Suppress internal library error logs using redirect_stdout and redirect_stderr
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
    results = {}

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = f"${price:.2f}"
        else:
            results[ticker] = "ERROR"

    # Visual border layout - exactly 30 characters wide
    border = "=" * 30
    print(border)
    print(f"|{'STOCK PRICE ALERT'.center(28)}|")
    print(border)
    for ticker in tickers:
        status = results[ticker]
        line = f"|  {ticker}: {status}"
        print(line.ljust(29) + "|")
    print(border)

    # If no stock prices can be successfully retrieved (all returned ERROR), exit(1)
    if all(val == "ERROR" for val in results.values()):
        sys.exit(1)

if __name__ == "__main__":
    main()
