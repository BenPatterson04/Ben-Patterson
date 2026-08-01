"""
Exercises for Lesson 02 — Data Structures

Run: python3 python/exercises/02_data_structures_exercises.py
Set SHOW_SOLUTION = True at the bottom once you've tried it yourself.
"""

# ---------------------------------------------------------------------------
# EXERCISE 1
# Given this list of daily closing prices for WTI crude, find:
#   - the highest closing price -> `wti_max`
#   - the lowest closing price -> `wti_min`
#   - the average closing price -> `wti_avg`
# Hint: Python has built-in max(), min(), sum(), len() functions.
wti_closes = [78.25, 79.10, 77.80, 81.20, 80.05, 76.90, 82.40]

# YOUR CODE HERE


# ---------------------------------------------------------------------------
# EXERCISE 2
# Build a dictionary called `positions` that maps commodity symbol -> net
# position (a positive number = long, negative = short), from this list of
# (symbol, side, quantity) trades. BUY increases the position, SELL decreases
# it. If a symbol has multiple trades, positions should net together.
#
# trades: [("WTI_CRUDE", "BUY", 500), ("WTI_CRUDE", "SELL", 200),
#          ("GOLD", "BUY", 50), ("WHEAT", "SELL", 1000)]
#
# Expected result:
#   {"WTI_CRUDE": 300, "GOLD": 50, "WHEAT": -1000}
trades = [
    ("WTI_CRUDE", "BUY", 500),
    ("WTI_CRUDE", "SELL", 200),
    ("GOLD", "BUY", 50),
    ("WHEAT", "SELL", 1000),
]

# YOUR CODE HERE (build the `positions` dict using a loop)


# ---------------------------------------------------------------------------
# EXERCISE 3
# Using the `positions` dict you just built, print one line per commodity
# in the form:  "WTI_CRUDE: LONG 300"  or  "WHEAT: SHORT 1000"
# (use the absolute value for the SHORT case — abs())

# YOUR CODE HERE


# ===========================================================================
SHOW_SOLUTION = False

if SHOW_SOLUTION:
    print("\n--- SOLUTIONS ---")

    # Exercise 1
    wti_max = max(wti_closes)
    wti_min = min(wti_closes)
    wti_avg = sum(wti_closes) / len(wti_closes)
    print(f"Ex1 max={wti_max} min={wti_min} avg={round(wti_avg, 2)}")

    # Exercise 2
    positions = {}
    for symbol, side, qty in trades:
        if symbol not in positions:
            positions[symbol] = 0
        if side == "BUY":
            positions[symbol] += qty
        else:
            positions[symbol] -= qty
    print("Ex2 positions:", positions)

    # Exercise 3
    for symbol, net in positions.items():
        direction = "LONG" if net >= 0 else "SHORT"
        print(f"Ex3 {symbol}: {direction} {abs(net)}")
