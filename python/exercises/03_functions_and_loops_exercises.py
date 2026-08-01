"""
Exercises for Lesson 03 — Functions, Loops, and Conditionals

Run: python3 python/exercises/03_functions_and_loops_exercises.py
Set SHOW_SOLUTION = True at the bottom once you've tried it yourself.
"""

# ---------------------------------------------------------------------------
# EXERCISE 1
# Write a function `notional_value(quantity, price)` that returns
# quantity * price. Then use it to print the notional value of
# 750 barrels of WTI at $79.50.
# Expected: 59625.0

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 2
# Write a function `classify_move(pct_change)` that returns:
#   "BIG UP"   if pct_change > 3
#   "BIG DOWN" if pct_change < -3
#   "FLAT"     otherwise
# Test it on: 4.2, -5.0, 0.5, -3.0, 3.0

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 3
# Below is a list of daily WTI closing prices. Write a loop that computes
# the day-over-day percent change for each day (compared to the previous
# day) and prints it. The first day has no previous day, so skip it.
#
# Formula: pct_change = (today - yesterday) / yesterday * 100
#
# Expected output (rounded to 2 decimals):
#   Day 2: 1.09%
#   Day 3: -1.64%
#   Day 4: 4.50%
#   Day 5: -1.41%
wti_closes = [78.25, 79.10, 77.80, 81.30, 80.15]

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 4 (combine functions + loops)
# Write a function `average_pnl(blotter)` that takes a list of trade dicts
# (each with keys "entry", "exit", "qty", "side") and returns the AVERAGE
# P&L across all trades. Reuse the calculate_pnl() function from the lesson
# file (it's copied below so this file runs standalone).

def calculate_pnl(entry_price, exit_price, quantity, side="BUY"):
    if side == "BUY":
        return (exit_price - entry_price) * quantity
    elif side == "SELL":
        return (entry_price - exit_price) * quantity
    else:
        raise ValueError(f"Unknown side: {side}")


blotter = [
    {"symbol": "WTI_CRUDE", "side": "BUY", "qty": 500, "entry": 78.25, "exit": 81.10},
    {"symbol": "GOLD", "side": "SELL", "qty": 50, "entry": 1975.30, "exit": 1960.00},
    {"symbol": "WHEAT", "side": "BUY", "qty": 2000, "entry": 6.10, "exit": 5.95},
]

# YOUR CODE HERE (define average_pnl and call it)


# ===========================================================================
SHOW_SOLUTION = False

if SHOW_SOLUTION:
    print("\n--- SOLUTIONS ---")

    # Exercise 1
    def notional_value(quantity, price):
        return quantity * price
    print("Ex1:", notional_value(750, 79.50))

    # Exercise 2
    def classify_move(pct_change):
        if pct_change > 3:
            return "BIG UP"
        elif pct_change < -3:
            return "BIG DOWN"
        else:
            return "FLAT"
    for val in [4.2, -5.0, 0.5, -3.0, 3.0]:
        print(f"Ex2 {val}: {classify_move(val)}")

    # Exercise 3
    print("Ex3:")
    for i in range(1, len(wti_closes)):
        yesterday = wti_closes[i - 1]
        today = wti_closes[i]
        pct_change = (today - yesterday) / yesterday * 100
        print(f"  Day {i + 1}: {pct_change:.2f}%")

    # Exercise 4
    def average_pnl(blotter):
        total = 0
        for trade in blotter:
            total += calculate_pnl(trade["entry"], trade["exit"], trade["qty"], trade["side"])
        return total / len(blotter)
    print("Ex4 average_pnl:", round(average_pnl(blotter), 2))
