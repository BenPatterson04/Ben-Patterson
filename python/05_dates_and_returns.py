"""
Lesson 05 — Dates, Returns, Rolling Windows, and Volatility

This is the lesson that starts to look like real desk analytics: daily
returns, moving averages, historical volatility, and correlation between
commodities.

Run: python3 python/05_dates_and_returns.py
"""

import pandas as pd

prices = pd.read_csv("data/commodity_prices.csv", parse_dates=["trade_date"])

# ---------------------------------------------------------------------------
# 1. Pivoting: one column per commodity, indexed by date
# ---------------------------------------------------------------------------
# This "wide" shape is much easier to work with when comparing commodities
# to each other.
close_prices = prices.pivot(index="trade_date", columns="symbol", values="close")
close_prices = close_prices.sort_index()

print("Wide-format closing prices (first 5 rows):")
print(close_prices.head())


# ---------------------------------------------------------------------------
# 2. Daily returns
# ---------------------------------------------------------------------------
# pct_change() computes (today - yesterday) / yesterday for every column
# at once — this is the return you'd use for risk and performance analysis.
daily_returns = close_prices.pct_change()

print("\nDaily returns (first 5 rows):")
print(daily_returns.head().round(4))

print("\nAverage daily return by commodity:")
print(daily_returns.mean().round(5))


# ---------------------------------------------------------------------------
# 3. Rolling (moving) averages — smoothing out day-to-day noise
# ---------------------------------------------------------------------------
# A 20-day moving average is one of the most common technical indicators.
wti_close = close_prices["WTI_CRUDE"]
wti_20d_ma = wti_close.rolling(window=20).mean()

comparison = pd.DataFrame({
    "close": wti_close,
    "ma_20": wti_20d_ma,
})
print("\nWTI close vs 20-day moving average (rows 19-23, once the MA has data):")
print(comparison.iloc[19:24].round(2))

# A simple momentum signal: price above its own moving average = uptrend
comparison["above_ma"] = comparison["close"] > comparison["ma_20"]
pct_days_above_ma = comparison["above_ma"].mean() * 100
print(f"\nWTI closed above its 20-day MA on {pct_days_above_ma:.1f}% of days")


# ---------------------------------------------------------------------------
# 4. Historical volatility
# ---------------------------------------------------------------------------
# Volatility is usually expressed as the ANNUALIZED standard deviation of
# daily returns. There are ~252 trading days in a year, so we scale the
# daily std dev by sqrt(252).
daily_vol = daily_returns.std()
annualized_vol = daily_vol * (252 ** 0.5)

print("\nAnnualized volatility by commodity:")
print((annualized_vol * 100).round(1).astype(str) + "%")


# ---------------------------------------------------------------------------
# 5. Correlation between commodities
# ---------------------------------------------------------------------------
# Do WTI and Brent crude move together? Correlation ranges from -1 (perfect
# opposite) to +1 (perfect together). Related commodities (like the two
# crude oil benchmarks) are usually highly correlated.
correlation_matrix = daily_returns.corr().round(2)
print("\nCorrelation matrix of daily returns:")
print(correlation_matrix)

wti_brent_corr = correlation_matrix.loc["WTI_CRUDE", "BRENT_CRUDE"]
print(f"\nWTI vs Brent correlation: {wti_brent_corr}")

print("\nLesson 05 done — you've now covered the Python fundamentals.")
print("Next: start python/exercises/, then move on to sql/01_create_tables.sql")
