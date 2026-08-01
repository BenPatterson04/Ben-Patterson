"""
Generates synthetic-but-realistic commodity market data for this course.

This is NOT real market data. It is randomly generated (with a fixed seed,
so it's the same every time you run it) to look and behave like real
commodity settlement prices and trades, so you can practice Python and SQL
without needing a paid data feed.

Run this once before starting the course:

    python3 data/generate_sample_data.py

It writes two files into data/:
    commodity_prices.csv  - daily settlement prices for 5 commodities
    trades.csv            - a simulated trade blotter for a small desk
"""

import csv
import random
from datetime import date, timedelta

random.seed(42)

# Roughly realistic starting prices and daily volatility (as a fraction of price)
COMMODITIES = {
    "WTI_CRUDE":   {"unit": "USD/bbl",  "start_price": 78.0,  "daily_vol": 0.020},
    "BRENT_CRUDE": {"unit": "USD/bbl",  "start_price": 82.0,  "daily_vol": 0.019},
    "NAT_GAS":     {"unit": "USD/MMBtu", "start_price": 2.60, "daily_vol": 0.035},
    "GOLD":        {"unit": "USD/oz",   "start_price": 1950.0, "daily_vol": 0.009},
    "WHEAT":       {"unit": "USD/bushel", "start_price": 6.20, "daily_vol": 0.017},
}

START_DATE = date(2024, 1, 2)
NUM_TRADING_DAYS = 250  # roughly one trading year

TRADERS = ["J.SMITH", "A.PATEL", "M.CHEN", "R.GARCIA"]


def business_days(start, count):
    """Yield `count` weekday dates starting from `start`."""
    d = start
    yielded = 0
    while yielded < count:
        if d.weekday() < 5:  # Mon-Fri
            yield d
            yielded += 1
        d += timedelta(days=1)


def generate_prices():
    dates = list(business_days(START_DATE, NUM_TRADING_DAYS))

    # WTI and Brent crude are two benchmarks for the same underlying
    # commodity (crude oil), so in real markets they move together very
    # closely. To make the correlation lesson later in the course actually
    # show that, generate a shared daily "oil market" shock (in standard
    # deviations) and blend it into both crude series alongside each one's
    # own idiosyncratic noise.
    oil_market_shock = [random.gauss(0, 1) for _ in dates]

    rows = []
    for symbol, spec in COMMODITIES.items():
        price = spec["start_price"]
        for i, d in enumerate(dates):
            # simple random walk with a small mean-reverting pull back to start_price
            if symbol in ("WTI_CRUDE", "BRENT_CRUDE"):
                # 80% shared oil-market move, 20% benchmark-specific noise
                shock_z = 0.8 * oil_market_shock[i] + 0.2 * random.gauss(0, 1)
            else:
                shock_z = random.gauss(0, 1)
            shock = shock_z * spec["daily_vol"] * price
            pull = (spec["start_price"] - price) * 0.01
            price = max(0.5, price + shock + pull)

            open_px = price * (1 + random.gauss(0, 0.002))
            high_px = max(open_px, price) * (1 + abs(random.gauss(0, 0.003)))
            low_px = min(open_px, price) * (1 - abs(random.gauss(0, 0.003)))
            volume = int(max(100, random.gauss(5000, 1200)))

            rows.append({
                "trade_date": d.isoformat(),
                "symbol": symbol,
                "unit": spec["unit"],
                "open": round(open_px, 4),
                "high": round(high_px, 4),
                "low": round(low_px, 4),
                "close": round(price, 4),
                "volume": volume,
            })
    return rows


def generate_trades(price_rows):
    """Create a simulated trade blotter using the generated prices as a reference."""
    # index closing prices by (date, symbol) for quick lookup
    close_by_key = {(r["trade_date"], r["symbol"]): r["close"] for r in price_rows}
    dates_by_symbol = {}
    for r in price_rows:
        dates_by_symbol.setdefault(r["symbol"], []).append(r["trade_date"])

    trades = []
    trade_id = 1
    for symbol, dates in dates_by_symbol.items():
        for d in dates:
            # not every commodity trades every day on this simulated desk
            if random.random() > 0.55:
                continue
            num_trades_today = random.randint(1, 3)
            for _ in range(num_trades_today):
                close_price = close_by_key[(d, symbol)]
                side = random.choice(["BUY", "SELL"])
                qty = random.choice([10, 25, 50, 100, 250, 500])
                # trades execute near the close, not exactly at it
                exec_price = round(close_price * (1 + random.gauss(0, 0.004)), 4)
                trades.append({
                    "trade_id": trade_id,
                    "trade_date": d,
                    "symbol": symbol,
                    "trader": random.choice(TRADERS),
                    "side": side,
                    "quantity": qty,
                    "price": exec_price,
                })
                trade_id += 1
    return trades


def write_csv(path, rows, fieldnames):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    price_rows = generate_prices()
    trade_rows = generate_trades(price_rows)

    write_csv(
        "data/commodity_prices.csv",
        price_rows,
        ["trade_date", "symbol", "unit", "open", "high", "low", "close", "volume"],
    )
    write_csv(
        "data/trades.csv",
        trade_rows,
        ["trade_id", "trade_date", "symbol", "trader", "side", "quantity", "price"],
    )

    print(f"Wrote {len(price_rows)} price rows to data/commodity_prices.csv")
    print(f"Wrote {len(trade_rows)} trade rows to data/trades.csv")
