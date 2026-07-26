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

    # Create the alert output
    border = "=" * 30
    header = f"= {'STOCK PRICE ALERT':^26} ="

    print(border)
    print(header)
    print(border)

    for ticker in tickers:
        if ticker in results:
            val_str = f"${results[ticker]:.2f}"
        else:
            val_str = "Error"
        line = f"= {ticker + ':':<10}{val_str:>16} ="
        print(line)

    print(border)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
