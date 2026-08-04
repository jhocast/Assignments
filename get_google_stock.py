import contextlib
import io
import sys
import yfinance as yf

def get_stock_price(ticker):
    # Suppress internal library logs to keep visual output clean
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
            results[ticker] = "Error"

    # Visual border format: exactly 30 characters wide
    width = 30
    inner_width = width - 2

    print("=" * width)
    print(f"|{'STOCK PRICE ALERT'.center(inner_width)}|")
    print("=" * width)

    for ticker in tickers:
        val = results[ticker]
        # Align tickers nicely inside the box
        # e.g., "  GOOG  : $356.65"
        # and "  GOOGL : $356.13"
        ticker_padded = f"  {ticker:<5} : {val}"
        print(f"|{ticker_padded.ljust(inner_width)}|")

    print("=" * width)

    # If no stock prices can be successfully retrieved, return exit code 1
    # Check if all results are "Error"
    if all(results[t] == "Error" for t in tickers):
        sys.exit(1)

if __name__ == "__main__":
    main()
