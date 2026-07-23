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

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price
        else:
            results[ticker] = None

    # Print the ALERT box
    width = 30
    content_width = width - 4
    border_char = "*"

    print(border_char * width)
    print(f"{border_char} {'STOCK PRICE ALERT'.center(content_width)} {border_char}")

    for ticker in tickers:
        val = results[ticker]
        if val is not None:
            text = f"{ticker}: ${val:.2f}"
        else:
            text = f"{ticker}: Error"
        print(f"{border_char} {text.ljust(content_width)} {border_char}")

    print(border_char * width)

    # Check if any price was retrieved
    any_success = any(v is not None for v in results.values())
    if not any_success:
        sys.exit(1)

if __name__ == "__main__":
    main()
