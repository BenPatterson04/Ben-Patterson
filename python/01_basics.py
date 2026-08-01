"""
Lesson 01 — Python Basics: variables, types, and arithmetic

Run this file with:  python3 python/01_basics.py

Everything below is real, runnable code. Read the comments, run the file,
then change numbers and re-run it to build intuition before moving to the
exercises.
"""

# ---------------------------------------------------------------------------
# 1. Variables and numeric types
# ---------------------------------------------------------------------------
# A commodity trader constantly converts between price, quantity, and
# notional (dollar) value. That's just arithmetic with variables.

barrels_per_lot = 1000          # 1 WTI futures contract = 1,000 barrels
price_per_barrel = 78.25        # USD per barrel (a float, i.e. decimal number)
num_lots = 5                    # an int, i.e. whole number

notional_value = barrels_per_lot * price_per_barrel * num_lots
print("Notional value of 5 WTI lots:", notional_value)

# type() tells you what kind of value something is
print(type(barrels_per_lot))     # <class 'int'>
print(type(price_per_barrel))    # <class 'float'>
print(type("WTI_CRUDE"))         # <class 'str'>


# ---------------------------------------------------------------------------
# 2. Strings
# ---------------------------------------------------------------------------
symbol = "WTI_CRUDE"
exchange = "NYMEX"

# f-strings (the f before the quote) let you embed variables directly in text
report_line = f"{symbol} trades on {exchange} at ${price_per_barrel} per barrel"
print(report_line)

# .upper(), .lower(), .strip() are common string methods
messy_symbol = "  wti_crude  "
clean_symbol = messy_symbol.strip().upper()
print(f"Cleaned symbol: '{clean_symbol}'")


# ---------------------------------------------------------------------------
# 3. Booleans and comparisons
# ---------------------------------------------------------------------------
position_limit = 10_000  # underscores in numbers are just readability separators
current_position = 12_500

is_over_limit = current_position > position_limit
print("Over risk limit?", is_over_limit)


# ---------------------------------------------------------------------------
# 4. Arithmetic operators
# ---------------------------------------------------------------------------
entry_price = 78.25
exit_price = 81.10
quantity = 500  # barrels

pnl = (exit_price - entry_price) * quantity
print(f"P&L on trade: ${pnl:,.2f}")   # :,.2f = comma separator, 2 decimal places

# % is the modulo (remainder) operator, // is integer (floor) division
lots_from_barrels = 3450 // 1000        # how many *full* 1,000-bbl lots
leftover_barrels = 3450 % 1000          # barrels left over after full lots
print(f"{3450} barrels = {lots_from_barrels} full lots + {leftover_barrels} barrels")


# ---------------------------------------------------------------------------
# 5. Unit conversion example (a very common real task)
# ---------------------------------------------------------------------------
# Natural gas is often quoted in USD/MMBtu but sometimes you need USD/therm.
# 1 MMBtu = 10 therms
price_per_mmbtu = 2.65
price_per_therm = price_per_mmbtu / 10
print(f"Nat gas: ${price_per_mmbtu}/MMBtu = ${price_per_therm}/therm")

print("\nLesson 01 done. Now try python/exercises/01_basics_exercises.py")
