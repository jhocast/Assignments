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
    results = {}

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = f"${price:.2f}"
        else:
            results[ticker] = "Error"

    border = "*" * 30
    title_line = f"* {'STOCK PRICE ALERT'.center(26)} *"

    print(border)
    print(title_line)
    print(border)
    for ticker in tickers:
        status = results[ticker]
        content = f"{ticker}: {status}"
        padded_content = content.ljust(26)
        print(f"* {padded_content} *")
    print(border)

    # If no stock prices could be successfully retrieved, exit with 1
    all_failed = all(results[ticker] == "Error" for ticker in tickers)
    if all_failed:
        sys.exit(1)

if __name__ == "__main__":
    main()
