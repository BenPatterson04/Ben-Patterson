"""
Lesson 02 — Data Structures: lists, dicts, and tuples

Run: python3 python/02_data_structures.py
"""

# ---------------------------------------------------------------------------
# 1. Lists — an ordered collection you can add to / change
# ---------------------------------------------------------------------------
# A list of the commodities this desk trades
commodities = ["WTI_CRUDE", "BRENT_CRUDE", "NAT_GAS", "GOLD", "WHEAT"]

print("All commodities:", commodities)
print("First commodity:", commodities[0])     # indexing starts at 0
print("Last commodity:", commodities[-1])     # -1 means "last item"
print("Number tracked:", len(commodities))

commodities.append("SILVER")                  # add to the end
print("After adding SILVER:", commodities)

commodities.remove("SILVER")                  # remove by value
print("After removing SILVER:", commodities)

# a list of settlement prices, same order as commodities above
settle_prices = [78.25, 82.40, 2.65, 1975.30, 6.10]

# zip() pairs up two lists item by item — very useful for matching
# a symbol to its price
for symbol, price in zip(commodities, settle_prices):
    print(f"{symbol}: ${price}")


# ---------------------------------------------------------------------------
# 2. Dictionaries — key/value lookups
# ---------------------------------------------------------------------------
# A dict is how you'd store "look up the price of X" style data.
# This is much closer to how real trading systems store contract data
# than a pair of parallel lists.

contract_specs = {
    "WTI_CRUDE": {"exchange": "NYMEX", "unit": "USD/bbl", "lot_size": 1000},
    "GOLD": {"exchange": "COMEX", "unit": "USD/oz", "lot_size": 100},
    "WHEAT": {"exchange": "CBOT", "unit": "USD/bushel", "lot_size": 5000},
}

# look up one commodity's spec
wti_spec = contract_specs["WTI_CRUDE"]
print(f"WTI trades on {wti_spec['exchange']}, lot size {wti_spec['lot_size']} {wti_spec['unit']}")

# .get() is safer than [] when a key might not exist — it won't crash
silver_spec = contract_specs.get("SILVER", "not tracked")
print("Silver spec:", silver_spec)

# looping over a dict's keys and values
for symbol, spec in contract_specs.items():
    print(f"{symbol} -> {spec['lot_size']} {spec['unit']} per lot on {spec['exchange']}")

# adding a new entry
contract_specs["NAT_GAS"] = {"exchange": "NYMEX", "unit": "USD/MMBtu", "lot_size": 10000}
print("Now tracking:", list(contract_specs.keys()))


# ---------------------------------------------------------------------------
# 3. Tuples — like a list, but fixed (immutable)
# ---------------------------------------------------------------------------
# Good for things that shouldn't change after creation, like a single
# trade record: (symbol, side, quantity, price)
trade = ("WTI_CRUDE", "BUY", 500, 78.25)
symbol, side, qty, price = trade   # "unpacking" a tuple into variables
print(f"Trade: {side} {qty} {symbol} @ {price}")

# a list of trades, each one a tuple
trade_blotter = [
    ("WTI_CRUDE", "BUY", 500, 78.25),
    ("GOLD", "SELL", 50, 1975.30),
    ("WHEAT", "BUY", 2000, 6.10),
]

total_notional = 0
for symbol, side, qty, price in trade_blotter:
    notional = qty * price
    total_notional += notional
    print(f"{side} {qty} {symbol} @ {price} = ${notional:,.2f} notional")

print(f"Total notional across blotter: ${total_notional:,.2f}")

print("\nLesson 02 done. Now try python/exercises/02_data_structures_exercises.py")
