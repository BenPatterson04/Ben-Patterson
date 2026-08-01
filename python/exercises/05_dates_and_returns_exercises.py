"""
Exercises for Lesson 05 — Dates, Returns, Rolling Windows, and Volatility

Prerequisite: python3 data/generate_sample_data.py
Run: python3 python/exercises/05_dates_and_returns_exercises.py
Set SHOW_SOLUTION = True at the bottom once you've tried it yourself.
"""

import pandas as pd

prices = pd.read_csv("data/commodity_prices.csv", parse_dates=["trade_date"])
close_prices = prices.pivot(index="trade_date", columns="symbol", values="close").sort_index()

# ---------------------------------------------------------------------------
# EXERCISE 1
# Compute a 50-day moving average of NAT_GAS closing prices, store it as
# `nat_gas_ma_50`. Print its last 5 values.

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 2
# Compute the annualized volatility (same method as the lesson: daily
# return std dev * sqrt(252)) for WHEAT only, store it as `wheat_ann_vol`
# (as a decimal, e.g. 0.25 for 25%, not multiplied by 100).

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 3
# Find the single worst day (biggest negative daily return) for GOLD across
# the whole dataset. Store the date as `worst_gold_day` and the return (as
# a decimal, e.g. -0.05) as `worst_gold_return`.
# Hint: daily_returns["GOLD"].idxmin() gets you the date of the minimum.

# YOUR CODE HERE


# ===========================================================================
SHOW_SOLUTION = False

if SHOW_SOLUTION:
    print("\n--- SOLUTIONS ---")

    # Exercise 1
    nat_gas_ma_50 = close_prices["NAT_GAS"].rolling(window=50).mean()
    print("Ex1:")
    print(nat_gas_ma_50.tail(5).round(3))

    # Exercise 2
    daily_returns = close_prices.pct_change()
    wheat_ann_vol = daily_returns["WHEAT"].std() * (252 ** 0.5)
    print("Ex2 wheat_ann_vol:", round(wheat_ann_vol, 4))

    # Exercise 3
    worst_gold_day = daily_returns["GOLD"].idxmin()
    worst_gold_return = daily_returns["GOLD"].min()
    print("Ex3 worst_gold_day:", worst_gold_day, "| return:", round(worst_gold_return, 4))
