"""
Exercises for Lesson 01 — Python Basics

Instructions:
  1. Scroll down to each EXERCISE block.
  2. Write your code where it says "# YOUR CODE HERE".
  3. Run this file: python3 python/exercises/01_basics_exercises.py
  4. Compare your answer to the printed "expected" value.
  5. Solutions are at the very bottom if you get stuck — try for real first.
"""

# ---------------------------------------------------------------------------
# EXERCISE 1
# You bought 3 lots of Brent crude. Each lot is 1,000 barrels.
# The price is $82.40 per barrel.
# Compute the total notional value and store it in a variable called
# `brent_notional`, then print it.
# Expected: 247200.0

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 2
# Gold is quoted at $1,975.30 per troy ounce. You hold 50 troy ounces.
# 1 troy ounce = 31.1035 grams.
# Compute the price per gram and store it as `gold_price_per_gram`.
# Expected: approximately 63.5 (rounded to 1 decimal)

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 3
# You entered a wheat trade at $6.10/bushel and exited at $6.45/bushel,
# for a quantity of 5,000 bushels.
# Compute the P&L and store it as `wheat_pnl`.
# Then compute whether the trade was profitable (`wheat_pnl > 0`) and store
# the True/False result as `wheat_profitable`.
# Expected P&L: 1750.0, expected profitable: True

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 4
# A trader's position limit is 8,000 barrels. Their current position is
# stored below. Write an f-string that prints:
#   "Position: 8500 barrels | Limit: 8000 barrels | Breach: True"
current_position = 8500
position_limit = 8000

# YOUR CODE HERE


# ===========================================================================
# Run this file to check your printed answers against the expected values
# above. Uncomment the block below once you've written your own code, to
# see the reference solution.
# ===========================================================================

SHOW_SOLUTION = False

if SHOW_SOLUTION:
    print("\n--- SOLUTIONS ---")

    # Exercise 1
    brent_notional = 3 * 1000 * 82.40
    print("Ex1 brent_notional:", brent_notional)

    # Exercise 2
    gold_price_per_oz = 1975.30
    gold_price_per_gram = gold_price_per_oz / 31.1035
    print("Ex2 gold_price_per_gram:", round(gold_price_per_gram, 1))

    # Exercise 3
    wheat_pnl = (6.45 - 6.10) * 5000
    wheat_profitable = wheat_pnl > 0
    print("Ex3 wheat_pnl:", wheat_pnl, "| profitable:", wheat_profitable)

    # Exercise 4
    breach = current_position > position_limit
    print(f"Ex4 Position: {current_position} barrels | Limit: {position_limit} barrels | Breach: {breach}")
