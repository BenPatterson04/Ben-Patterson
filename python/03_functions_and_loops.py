"""
Lesson 03 — Functions, Loops, and Conditionals

Run: python3 python/03_functions_and_loops.py
"""

# ---------------------------------------------------------------------------
# 1. Why functions? Reusable, testable pieces of logic.
# ---------------------------------------------------------------------------
# Instead of writing the P&L formula every time, write it once as a function.

def calculate_pnl(entry_price, exit_price, quantity, side="BUY"):
    """
    Return the profit/loss on a trade.

    side="BUY" means you're long: you profit when exit > entry.
    side="SELL" means you're short: you profit when exit < entry.
    """
    if side == "BUY":
        return (exit_price - entry_price) * quantity
    elif side == "SELL":
        return (entry_price - exit_price) * quantity
    else:
        raise ValueError(f"Unknown side: {side}")


pnl_1 = calculate_pnl(78.25, 81.10, 500, side="BUY")
pnl_2 = calculate_pnl(82.40, 80.00, 300, side="SELL")
print(f"Long trade P&L: ${pnl_1:,.2f}")
print(f"Short trade P&L: ${pnl_2:,.2f}")


# ---------------------------------------------------------------------------
# 2. Conditionals (if / elif / else) — risk limit checks
# ---------------------------------------------------------------------------

def check_risk_limit(position, limit):
    """Classify a position against a risk limit."""
    if abs(position) > limit:
        return "BREACH"
    elif abs(position) > limit * 0.8:
        return "WARNING"
    else:
        return "OK"


for position in [4000, 8200, 9500, 11000]:
    status = check_risk_limit(position, limit=10000)
    print(f"Position {position}: {status}")


# ---------------------------------------------------------------------------
# 3. Loops over real trade data
# ---------------------------------------------------------------------------
# A small trade blotter: each dict is one trade
blotter = [
    {"symbol": "WTI_CRUDE", "side": "BUY", "qty": 500, "entry": 78.25, "exit": 81.10},
    {"symbol": "GOLD", "side": "SELL", "qty": 50, "entry": 1975.30, "exit": 1960.00},
    {"symbol": "WHEAT", "side": "BUY", "qty": 2000, "entry": 6.10, "exit": 5.95},
    {"symbol": "NAT_GAS", "side": "SELL", "qty": 1000, "entry": 2.65, "exit": 2.80},
]

total_pnl = 0
winning_trades = 0

for trade in blotter:
    pnl = calculate_pnl(trade["entry"], trade["exit"], trade["qty"], trade["side"])
    total_pnl += pnl
    if pnl > 0:
        winning_trades += 1
    print(f"{trade['side']:4} {trade['symbol']:12} qty={trade['qty']:>5} -> P&L: ${pnl:>10,.2f}")

win_rate = winning_trades / len(blotter) * 100
print(f"\nTotal P&L: ${total_pnl:,.2f}")
print(f"Win rate: {win_rate:.0f}% ({winning_trades}/{len(blotter)} trades)")


# ---------------------------------------------------------------------------
# 4. A slightly bigger example: flagging trades that breach a limit
# ---------------------------------------------------------------------------

def flag_large_trades(blotter, notional_limit):
    """Return a list of trades whose notional value exceeds notional_limit."""
    flagged = []
    for trade in blotter:
        notional = trade["qty"] * trade["entry"]
        if notional > notional_limit:
            flagged.append(trade)
    return flagged


large_trades = flag_large_trades(blotter, notional_limit=50000)
print(f"\n{len(large_trades)} trade(s) exceed the $50,000 notional limit:")
for t in large_trades:
    print(f"  {t['side']} {t['qty']} {t['symbol']} @ {t['entry']}")

print("\nLesson 03 done. Now try python/exercises/03_functions_and_loops_exercises.py")
