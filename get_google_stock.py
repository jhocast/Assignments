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
            # Fetching the most recent closing price
            data = stock.history(period="1d")
            if data.empty:
                return None
            price = data["Close"].iloc[-1]
            return price
        except Exception:
            return None

def format_line(content, width=30, border_char="*"):
    inside_width = width - 2
    if len(content) > inside_width:
        content = content[:inside_width]
    padded = content.ljust(inside_width)
    return f"{border_char}{padded}{border_char}"

def format_centered(content, width=30, border_char="*"):
    inside_width = width - 2
    if len(content) > inside_width:
        content = content[:inside_width]
    padded = content.center(inside_width)
    return f"{border_char}{padded}{border_char}"

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = f"${price:.2f}"
        else:
            results[ticker] = "Error"

    border = "*" * 30
    print(border)
    print(format_centered("STOCK PRICE ALERT"))
    print(border)
    print(format_line(f" GOOG:  {results['GOOG']}"))
    print(format_line(f" GOOGL: {results['GOOGL']}"))
    print(border)

    successful_retrieval = any(val != "Error" for val in results.values())
    if not successful_retrieval:
        sys.exit(1)

if __name__ == "__main__":
    main()
