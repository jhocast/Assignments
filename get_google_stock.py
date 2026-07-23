import contextlib
import io
import sys
import yfinance as yf

def get_stock_price(ticker):
    f_stdout = io.StringIO()
    f_stderr = io.StringIO()
    with contextlib.redirect_stdout(f_stdout), contextlib.redirect_stderr(f_stderr):
        try:
            stock = yf.Ticker(ticker)
            data = stock.history(period="1d")
            if data.empty:
                return None
            price = data["Close"].iloc[-1]
            return float(price)
        except Exception:
            return None

def format_line(text, width=30):
    content_width = width - 2
    text = text[:content_width]
    padded_text = text.ljust(content_width)
    return f"*{padded_text}*"

def format_centered_line(text, width=30):
    content_width = width - 2
    text = text[:content_width]
    padded_text = text.center(content_width)
    return f"*{padded_text}*"

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = f"${price:.2f}"
        else:
            results[ticker] = "Error"

    width = 30
    border = "*" * width
    print(border)
    print(format_centered_line("STOCK PRICE ALERT", width))
    print(border)
    for ticker in tickers:
        val = results[ticker]
        print(format_line(f" {ticker}: {val}", width))
    print(border)

    success = any(results[ticker] != "Error" for ticker in tickers)
    if not success:
        sys.exit(1)

if __name__ == "__main__":
    main()
