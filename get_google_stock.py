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
        return f"Error: {e}"

def main():
    tickers = ["GOOG", "GOOGL"]
    width = 30

    print("=" * width)
    print("STOCK PRICE ALERT".center(width))
    print("=" * width)

    retrieved_any = False
    for ticker in tickers:
        price = get_stock_price(ticker)
        if isinstance(price, (int, float)):
            print(f"{ticker}: ${price:.2f}")
            retrieved_any = True
        else:
            # Ticker-level error reporting
            error_msg = price if price else "No data"
            print(f"{ticker}: {error_msg}")

    print("=" * width)

    if not retrieved_any:
        sys.exit(1)

if __name__ == "__main__":
    main()
