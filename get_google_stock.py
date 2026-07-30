import yfinance as yf
import sys
import contextlib
import io

def get_stock_price(ticker):
    f_stdout = io.StringIO()
    f_stderr = io.StringIO()
    # Suppress internal library error logs using contextlib.redirect_stdout and contextlib.redirect_stderr
    with contextlib.redirect_stdout(f_stdout), contextlib.redirect_stderr(f_stderr):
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

    # The visual border must be exactly 30 characters wide
    # Header: "STOCK PRICE ALERT"
    # To format it centered with exact width of 30, we can use format options:
    # "====== STOCK PRICE ALERT =====" or similar, but the prompt says:
    # "visual border (exactly 30 characters wide) including ticker-level error reporting."
    # Let's design a nice visual alert of exactly 30 characters wide.
    # Header line:
    # ==============================
    # ==    STOCK PRICE ALERT     ==
    # ==============================
    # We should make sure every line within/including the border is exactly 30 characters wide.

    border = "=" * 30
    print(border)

    # "==    STOCK PRICE ALERT     ==" -> length: 2 + 4 + 17 + 5 + 2 = 30?
    # Let's build a centered helper
    def format_line(text):
        # We want to format '== text ==' where the total length is 30.
        # The inner width is 30 - 4 = 26.
        # Left-pad and right-pad
        inner_width = 26
        if len(text) > inner_width:
            text = text[:inner_width]
        left_padding = (inner_width - len(text)) // 2
        right_padding = inner_width - len(text) - left_padding
        return f"=={' ' * left_padding}{text}{' ' * right_padding}=="

    print(format_line("STOCK PRICE ALERT"))
    print(border)

    # Results formatting
    # If a ticker isn't retrieved, ticker-level error reporting: "GOOG: Error"
    for ticker in tickers:
        if ticker in results:
            price_str = f"{ticker}: ${results[ticker]:.2f}"
            print(format_line(price_str))
        else:
            print(format_line(f"{ticker}: Error"))

    print(border)

    # Return a non-zero exit code if no stock prices can be successfully retrieved
    if not results:
        sys.exit(1)

if __name__ == "__main__":
    main()
