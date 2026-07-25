import yfinance as yf
import sys
import contextlib
import io

def get_stock_price(ticker):
    # Suppress internal library error/warning logs from yfinance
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
            return float(price)
        except Exception:
            return None

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}
    any_success = False

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price
            any_success = True
        else:
            results[ticker] = "Error"

    # Output within a formatted 'STOCK PRICE ALERT' visual border (exactly 30 characters wide)
    print("*" * 30)
    print(f"*{'STOCK PRICE ALERT':^28}*")
    print("*" * 30)
    for ticker in tickers:
        val = results[ticker]
        if isinstance(val, float):
            line = f"{ticker}: ${val:.2f}"
        else:
            line = f"{ticker}: {val}"
        print(f"*{f' {line}':<28}*")
    print("*" * 30)

    if not any_success:
        sys.exit(1)

if __name__ == "__main__":
    main()
