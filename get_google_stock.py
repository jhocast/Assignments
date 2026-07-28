import yfinance as yf
import sys
import contextlib
import io

def format_line(text, align="left"):
    # Total width is 30.
    # Border is '* ' on left and ' *' on right, which is 4 chars total.
    # So inner width is 30 - 4 = 26.
    inner_width = 26
    if align == "center":
        padded = text.center(inner_width)
    else:
        padded = text.ljust(inner_width)
    return f"* {padded} *"

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}

    # Suppress all stdout and stderr during yfinance operations
    f = io.StringIO()
    with contextlib.redirect_stdout(f), contextlib.redirect_stderr(f):
        for ticker in tickers:
            try:
                stock = yf.Ticker(ticker)
                data = stock.history(period="1d")
                if not data.empty:
                    results[ticker] = data["Close"].iloc[-1]
                else:
                    results[ticker] = None
            except Exception:
                results[ticker] = None

    # Print the alert within a 30-character wide border
    border = "*" * 30
    print(border)
    print(format_line("STOCK PRICE ALERT", "center"))
    print(format_line(""))

    for ticker in tickers:
        price = results.get(ticker)
        if price is not None:
            print(format_line(f"{ticker}: ${price:.2f}"))
        else:
            print(format_line(f"{ticker}: Error"))

    print(border)

    # Check if we successfully retrieved any stock prices
    success = any(price is not None for price in results.values())
    if not success:
        sys.exit(1)

if __name__ == "__main__":
    main()
