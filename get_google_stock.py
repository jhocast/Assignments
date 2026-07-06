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
    errors = []
    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price
        else:
            errors.append(ticker)

    if results:
        print("*" * 30)
        print("*      STOCK PRICE ALERT     *")
        print("*" * 30)
        for ticker, price in results.items():
            # Total width 30:
            # '* ' (2) + ticker (6) + ' : $' (4) + price (8.2f) (8) + '         *' (10) = 30
            print(f"* {ticker:6} : ${price:8.2f}         *")
        print("*" * 30)

    if errors:
        for ticker in errors:
            print(f"Could not retrieve price for {ticker}")

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
