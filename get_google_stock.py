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

    # Output within a formatted 'STOCK PRICE ALERT' visual border (exactly 30 characters wide)
    border = "=" * 30
    print(border)
    print(f"= {'STOCK PRICE ALERT'.center(26)} =")
    print(border)

    for ticker in tickers:
        if ticker in results:
            content = f"{ticker}: ${results[ticker]:.2f}"
        else:
            content = f"Could not retrieve {ticker}"
        # Print content within the 30-character border
        # Content width inside the border should be exactly 26 characters
        print(f"= {content.ljust(26)} =")

    print(border)

    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
