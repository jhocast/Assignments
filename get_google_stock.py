import yfinance as yf
import sys
import contextlib
import io

def get_stock_price(ticker):
    # Suppress internal library error logs using contextlib.redirect_stdout and contextlib.redirect_stderr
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
            results[ticker] = price

    border_char = "*"
    width = 30
    line_border = border_char * width

    print(line_border)
    print(f"{border_char} {'STOCK PRICE ALERT'.center(width - 4)} {border_char}")
    print(line_border)

    for ticker in tickers:
        if ticker in results:
            price_str = f"{ticker}: ${results[ticker]:.2f}"
        else:
            price_str = f"{ticker}: ERROR"
        print(f"{border_char} {price_str.ljust(width - 4)} {border_char}")

    print(line_border)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
