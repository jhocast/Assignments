import yfinance as yf
import sys
import contextlib
import io

def get_stock_price(ticker):
    # Suppress yfinance internal logs
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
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
    width = 30
    border = "=" * width

    print(border)
    print("STOCK PRICE ALERT".center(width))
    print(border)

    success_count = 0
    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            line = f"{ticker}: ${price:.2f}"
            print(line.center(width))
            success_count += 1
        else:
            line = f"{ticker}: Error"
            print(line.center(width))

    print(border)

    if success_count == 0:
        sys.exit(1)

if __name__ == "__main__":
    main()
