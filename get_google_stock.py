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
        # Standard error reporting is handled in main
        return None

def main():
    tickers = ["GOOG", "GOOGL"]
    width = 30

    print("=" * width)
    print("STOCK PRICE ALERT".center(width))
    print("=" * width)

    results_found = False
    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            print(f"{ticker}: ${price:.2f}")
            results_found = True
        else:
            print(f"{ticker}: Error")

    print("=" * width)

    if not results_found:
        sys.exit(1)

if __name__ == "__main__":
    main()
