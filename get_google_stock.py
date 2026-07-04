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
    except Exception as e:
        print(f"Error fetching {ticker}: {e}")
        return None

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}

    print("*" * 30)
    print("*      STOCK PRICE ALERT     *")
    print("*" * 30)

    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price
            print(f"* {ticker}: ${price:.2f}".ljust(29) + "*")
        else:
            print(f"* Could not retrieve {ticker}".ljust(29) + "*")

    print("*" * 30)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
