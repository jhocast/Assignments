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
        # Ticker-level error reporting
        return None

def main():
    tickers = ["GOOG", "GOOGL"]
    results = {}
    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = price

    if not results:
        sys.exit(1)

    # Visual Alert Border (exactly 30 characters wide)
    border = "*" * 30
    print(border)
    print("*     STOCK PRICE ALERT      *")
    print(border)
    for ticker in tickers:
        if ticker in results:
            line = f"* {ticker}: ${results[ticker]:.2f}"
        else:
            line = f"* {ticker}: Could not retrieve"

        # Ensure the line is exactly 30 characters wide
        if len(line) >= 29:
            line = line[:26] + "..."
        padding = " " * (29 - len(line))
        print(f"{line}{padding}*")
    print(border)

if __name__ == "__main__":
    main()
