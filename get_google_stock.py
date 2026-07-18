import yfinance as yf
import sys
import contextlib
import io

def get_stock_price(ticker):
    # Suppress internal library logs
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

def format_centered(text):
    padding = 28 - len(text)
    left_pad = padding // 2
    right_pad = padding - left_pad
    return f"*{' ' * left_pad}{text}{' ' * right_pad}*"

def format_left_aligned(text):
    content = f" {text}"
    spaces = 28 - len(content)
    return f"*{content}{' ' * spaces}*"

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}
    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price

    # Output alert in exactly 30 characters wide visual border
    border = "*" * 30
    print(border)
    print(format_centered("STOCK PRICE ALERT"))
    print(border)
    for ticker in tickers:
        if ticker in results:
            print(format_left_aligned(f"{ticker}: ${results[ticker]:.2f}"))
        else:
            print(format_left_aligned(f"{ticker}: Error"))
    print(border)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
