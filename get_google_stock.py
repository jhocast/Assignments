import contextlib
import io
import sys
import yfinance as yf

def get_stock_price(ticker):
    stdout_capture = io.StringIO()
    stderr_capture = io.StringIO()
    with contextlib.redirect_stdout(stdout_capture), contextlib.redirect_stderr(stderr_capture):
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

def print_border_line():
    print("*" * 30)

def print_content_line(content):
    inner_width = 26
    if len(content) > inner_width:
        content = content[:inner_width]
    padding = inner_width - len(content)
    print(f"* {content}{' ' * padding} *")

def print_centered_line(content):
    inner_width = 26
    if len(content) > inner_width:
        content = content[:inner_width]
    padding_total = inner_width - len(content)
    padding_left = padding_total // 2
    padding_right = padding_total - padding_left
    print(f"* {' ' * padding_left}{content}{' ' * padding_right} *")

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}
    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price

    print_border_line()
    print_centered_line("STOCK PRICE ALERT")
    print_content_line("")

    for ticker in tickers:
        if ticker in results:
            print_content_line(f"{ticker}: ${results[ticker]:.2f}")
        else:
            print_content_line(f"{ticker}: Error")

    print_border_line()

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
