"""
MarketVision — command-line stock analysis companion.

Fetches historical prices from Yahoo Finance and plots price with moving
averages, annualized volatility, and RSI. Optionally exports the enriched
data to CSV.

Usage:
    python stock.py                         # defaults to AAPL, last ~5 years
    python stock.py MSFT
    python stock.py TSLA --start 2021-01-01 --end 2024-01-01 --csv out.csv
"""

import argparse
import sys

import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch and chart a stock's history.")
    parser.add_argument("ticker", nargs="?", default="AAPL", help="Ticker symbol (default: AAPL)")
    parser.add_argument("--start", default="2020-01-01", help="Start date YYYY-MM-DD")
    parser.add_argument("--end", default=None, help="End date YYYY-MM-DD (default: today)")
    parser.add_argument("--csv", default=None, help="Optional path to save enriched data as CSV")
    return parser.parse_args()


def calculate_rsi(close: pd.Series, window: int = 14) -> pd.Series:
    """Wilder's RSI."""
    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1 / window, min_periods=window, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / window, min_periods=window, adjust=False).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def fetch_data(ticker: str, start: str, end: str | None) -> pd.DataFrame:
    data = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    if data.empty:
        sys.exit(f"No data returned for '{ticker}'. Check the symbol and date range.")
    # Recent yfinance versions return MultiIndex columns even for a single ticker.
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    return data


def main() -> None:
    args = parse_args()
    ticker = args.ticker.upper()

    data = fetch_data(ticker, args.start, args.end)

    # --- Indicators ---
    close = data["Close"]
    data["SMA50"] = close.rolling(window=50).mean()
    data["SMA200"] = close.rolling(window=200).mean()
    data["Daily_Return"] = close.pct_change()
    data["Volatility"] = data["Daily_Return"].rolling(window=30).std() * (252 ** 0.5)
    data["RSI"] = calculate_rsi(close)

    if args.csv:
        data.to_csv(args.csv)
        print(f"Saved enriched data to {args.csv}")

    # --- Plot: price + moving averages ---
    plt.style.use("seaborn-v0_8-whitegrid")

    fig, (ax1, ax2, ax3) = plt.subplots(
        3, 1, figsize=(14, 12), sharex=True, gridspec_kw={"height_ratios": [3, 1, 1]}
    )

    ax1.plot(close, label="Close Price", alpha=0.8)
    ax1.plot(data["SMA50"], label="50-Day SMA", linestyle="--")
    ax1.plot(data["SMA200"], label="200-Day SMA", linestyle="--")
    ax1.set_title(f"{ticker} Price with Moving Averages", fontsize=16)
    ax1.set_ylabel("Price (USD)")
    ax1.legend()

    ax2.plot(data["Volatility"], label="30-Day Annualized Volatility", color="purple")
    ax2.set_ylabel("Volatility")
    ax2.legend()

    ax3.plot(data["RSI"], label="RSI (14)", color="teal")
    ax3.axhline(70, color="red", linestyle="--", linewidth=0.8, alpha=0.6)
    ax3.axhline(30, color="green", linestyle="--", linewidth=0.8, alpha=0.6)
    ax3.set_ylabel("RSI")
    ax3.set_ylim(0, 100)
    ax3.set_xlabel("Date")
    ax3.legend()

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
