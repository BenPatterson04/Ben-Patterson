"""
Lesson 04 — pandas Basics: loading and exploring price data

pandas is THE tool for working with tabular data (rows/columns) in Python.
Every quant/trading desk uses it daily. A DataFrame is basically a
spreadsheet you can manipulate with code.

Before running this, make sure you've generated the sample data:
    python3 data/generate_sample_data.py

Run this lesson:  python3 python/04_pandas_intro.py
"""

import pandas as pd

# ---------------------------------------------------------------------------
# 1. Loading data
# ---------------------------------------------------------------------------
prices = pd.read_csv("data/commodity_prices.csv", parse_dates=["trade_date"])

print("Shape (rows, columns):", prices.shape)
print("\nColumn names:", list(prices.columns))
print("\nFirst 5 rows:")
print(prices.head())

print("\nData types:")
print(prices.dtypes)


# ---------------------------------------------------------------------------
# 2. Filtering — the DataFrame equivalent of SQL's WHERE clause
# ---------------------------------------------------------------------------
# Just WTI crude rows
wti = prices[prices["symbol"] == "WTI_CRUDE"]
print(f"\nWTI rows: {len(wti)}")

# WTI rows where the close was above $85
wti_high = wti[wti["close"] > 85]
print(f"WTI days closing above $85: {len(wti_high)}")

# Multiple conditions: use & (and) / | (or), and wrap each condition in ()
wti_big_volume_high_price = wti[(wti["close"] > 85) & (wti["volume"] > 6000)]
print(f"WTI days close>85 AND volume>6000: {len(wti_big_volume_high_price)}")


# ---------------------------------------------------------------------------
# 3. Sorting and selecting columns
# ---------------------------------------------------------------------------
top_5_wti_days = wti.sort_values("close", ascending=False).head(5)
print("\nTop 5 highest-closing WTI days:")
print(top_5_wti_days[["trade_date", "close", "volume"]])


# ---------------------------------------------------------------------------
# 4. Aggregation — the DataFrame equivalent of SQL's GROUP BY
# ---------------------------------------------------------------------------
# Average closing price per commodity, across the whole year
avg_close_by_symbol = prices.groupby("symbol")["close"].mean().round(2)
print("\nAverage close price by symbol:")
print(avg_close_by_symbol)

# Multiple aggregations at once
summary = prices.groupby("symbol")["close"].agg(["min", "max", "mean", "std"]).round(2)
print("\nFull summary stats by symbol:")
print(summary)


# ---------------------------------------------------------------------------
# 5. Creating new columns
# ---------------------------------------------------------------------------
# Daily range as a % of the close — a simple measure of how volatile that
# day was
wti = wti.copy()  # avoid a pandas warning about modifying a filtered slice
wti["daily_range_pct"] = (wti["high"] - wti["low"]) / wti["close"] * 100

print("\nWTI daily range % — first 5 rows:")
print(wti[["trade_date", "high", "low", "close", "daily_range_pct"]].head())

print(f"\nAverage WTI daily range: {wti['daily_range_pct'].mean():.2f}%")

print("\nLesson 04 done. Now try python/05_dates_and_returns.py")
