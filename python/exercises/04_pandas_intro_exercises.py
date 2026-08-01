"""
Exercises for Lesson 04 — pandas Basics

Prerequisite: python3 data/generate_sample_data.py
Run: python3 python/exercises/04_pandas_intro_exercises.py
Set SHOW_SOLUTION = True at the bottom once you've tried it yourself.
"""

import pandas as pd

prices = pd.read_csv("data/commodity_prices.csv", parse_dates=["trade_date"])

# ---------------------------------------------------------------------------
# EXERCISE 1
# Filter `prices` down to just GOLD rows, store it as `gold`.
# Then find the single row with the highest `close` price for gold and
# store it as `gold_peak` (hint: sort_values + head(1), or use idxmax).
# Print gold_peak's trade_date and close.

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 2
# For NAT_GAS only, compute the average `volume` traded per month.
# Hint: prices["trade_date"].dt.to_period("M") gives you a year-month you
# can group by.

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 3
# Using groupby, find which commodity (symbol) has the HIGHEST average
# daily volume across the whole dataset. Store the symbol name (a string)
# as `highest_volume_symbol`.

# YOUR CODE HERE


# ===========================================================================
SHOW_SOLUTION = False

if SHOW_SOLUTION:
    print("\n--- SOLUTIONS ---")

    # Exercise 1
    gold = prices[prices["symbol"] == "GOLD"]
    gold_peak = gold.sort_values("close", ascending=False).iloc[0]
    print("Ex1:", gold_peak["trade_date"], gold_peak["close"])

    # Exercise 2
    nat_gas = prices[prices["symbol"] == "NAT_GAS"].copy()
    nat_gas["month"] = nat_gas["trade_date"].dt.to_period("M")
    avg_volume_by_month = nat_gas.groupby("month")["volume"].mean().round(0)
    print("Ex2:")
    print(avg_volume_by_month)

    # Exercise 3
    avg_volume_by_symbol = prices.groupby("symbol")["volume"].mean()
    highest_volume_symbol = avg_volume_by_symbol.idxmax()
    print("Ex3 highest_volume_symbol:", highest_volume_symbol)
