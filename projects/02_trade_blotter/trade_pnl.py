"""
Project 02 — Average-Cost P&L Calculator

Computes REALIZED and UNREALIZED P&L per trader, per symbol, using
average-cost accounting:
  - Buying while flat or long increases your position and updates your
    average entry price.
  - Selling while long REALIZES P&L on the shares sold, at
    (sell_price - avg_entry_price) * quantity_sold.
  - Symmetric logic applies for short positions (SELL to open short,
    BUY to cover).
  - Whatever position remains open at the end is valued against the most
    recent close price to get UNREALIZED P&L.

This is intentionally done in Python rather than SQL: average-cost P&L is
a running, stateful calculation (each trade depends on the position built
up by all previous trades), which is exactly the kind of logic that's
awkward in SQL and natural in a loop. Compare this file with
pnl_queries.sql, which handles the questions plain SQL answers well
(current exposure, notional traded, etc).

Prerequisites:
    python3 data/generate_sample_data.py
    python3 sql/build_database.py

Run:
    python3 projects/02_trade_blotter/trade_pnl.py
"""

import sqlite3
from collections import defaultdict

DB_PATH = "data/trading.db"


def load_trades(conn):
    cur = conn.execute(
        "SELECT trade_date, symbol, trader, side, quantity, price "
        "FROM trades ORDER BY trade_date, trade_id"
    )
    return cur.fetchall()


def load_latest_close(conn):
    """Return {symbol: latest close price} using the most recent trade_date."""
    cur = conn.execute(
        """
        SELECT symbol, close FROM prices
        WHERE trade_date = (SELECT MAX(trade_date) FROM prices)
        """
    )
    return dict(cur.fetchall())


class Position:
    """Tracks average-cost basis and realized P&L for one trader/symbol."""

    def __init__(self):
        self.quantity = 0        # positive = long, negative = short
        self.avg_price = 0.0     # average entry price of the open position
        self.realized_pnl = 0.0

    def apply_trade(self, side, qty, price):
        signed_qty = qty if side == "BUY" else -qty

        # Case 1: flat, or adding to a position in the same direction
        if self.quantity == 0 or (self.quantity > 0) == (signed_qty > 0):
            new_quantity = self.quantity + signed_qty
            total_cost = self.avg_price * abs(self.quantity) + price * abs(signed_qty)
            self.avg_price = total_cost / abs(new_quantity) if new_quantity != 0 else 0.0
            self.quantity = new_quantity
            return

        # Case 2: trade reduces or reverses an existing position
        closing_qty = min(abs(signed_qty), abs(self.quantity))
        if self.quantity > 0:
            # was long, now selling: profit if price > avg_price
            self.realized_pnl += (price - self.avg_price) * closing_qty
        else:
            # was short, now buying: profit if price < avg_price
            self.realized_pnl += (self.avg_price - price) * closing_qty

        self.quantity += signed_qty

        # if the trade was bigger than the open position, it flips
        # direction and opens a brand new position at this trade's price
        remaining = abs(signed_qty) - closing_qty
        if remaining > 0:
            self.avg_price = price


def compute_pnl(trades):
    positions = defaultdict(Position)
    for trade_date, symbol, trader, side, qty, price in trades:
        positions[(trader, symbol)].apply_trade(side, qty, price)
    return positions


def report(positions, latest_close):
    print(f"{'Trader':<10}{'Symbol':<14}{'Position':>10}{'Avg Price':>12}"
          f"{'Realized P&L':>16}{'Unrealized P&L':>16}{'Total P&L':>14}")
    print("-" * 92)

    total_realized = 0.0
    total_unrealized = 0.0

    for (trader, symbol), pos in sorted(positions.items()):
        close = latest_close.get(symbol, pos.avg_price)
        unrealized = (close - pos.avg_price) * pos.quantity
        total = pos.realized_pnl + unrealized

        total_realized += pos.realized_pnl
        total_unrealized += unrealized

        print(f"{trader:<10}{symbol:<14}{pos.quantity:>10}{pos.avg_price:>12.4f}"
              f"{pos.realized_pnl:>16,.2f}{unrealized:>16,.2f}{total:>14,.2f}")

    print("-" * 92)
    print(f"{'TOTAL':<24}{'':>10}{'':>12}{total_realized:>16,.2f}"
          f"{total_unrealized:>16,.2f}{total_realized + total_unrealized:>14,.2f}")


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    trades = load_trades(conn)
    latest_close = load_latest_close(conn)
    conn.close()

    positions = compute_pnl(trades)
    report(positions, latest_close)
