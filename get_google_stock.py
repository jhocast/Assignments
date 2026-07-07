import yfinance as yf
import sys

def get_stock_price(ticker):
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
    width = 30
    print("*" * width)
    print("*     STOCK PRICE ALERT      *")
    print("*" * width)

    any_success = False
    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            any_success = True
            content = f"* {ticker}: ${price:.2f}"
        else:
            content = f"* {ticker}: Error"

        # Ensure the line is exactly 30 characters wide
        line = content.ljust(width - 1) + "*"
        print(line)

    print("*" * width)

    if not any_success:
        sys.exit(1)

if __name__ == "__main__":
    main()
