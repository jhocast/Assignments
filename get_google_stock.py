import yfinance as yf
import sys
import contextlib
import os

def get_stock_price(ticker):
    try:
        with open(os.devnull, 'w') as fnull:
            with contextlib.redirect_stderr(fnull), contextlib.redirect_stdout(fnull):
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
    results = {}
    success_count = 0
    for ticker in tickers:
        price = get_stock_price(ticker)
        if price is not None:
            results[ticker] = f"${price:.2f}"
            success_count += 1
        else:
            results[ticker] = "Error"

    # Define layout (exactly 30 characters wide)
    border = "=" * 30
    print(border)

    # Title line
    title = "STOCK PRICE ALERT"
    # To center inside | ... | we have 26 characters of inner width
    # 30 chars wide total: '|' (1) + ' ' (1) + 26 chars + ' ' (1) + '|' (1)
    title_padded = f"| {title.center(26)} |"
    print(title_padded)
    print(border)

    # Ticker lines
    for ticker in tickers:
        val = results[ticker]
        line_content = f"{ticker}: {val}"
        line_padded = f"| {line_content:<26} |"
        print(line_padded)

    print(border)

    if success_count == 0:
        sys.exit(1)

if __name__ == "__main__":
    main()
