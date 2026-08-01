# Python & SQL for Commodity Trading

A hands-on, beginner-friendly course for learning Python and SQL through the
lens of commodity trading (crude oil, natural gas, gold, and wheat). The goal
is to build the practical skills that commodity trading, structuring, and
analyst roles actually screen for — not abstract "learn to code" exercises.

You do not need any prior programming or database experience. You do need
roughly 30-60 minutes a day and a willingness to actually type the code
yourself instead of copy-pasting.

## Why this structure

Trading desks care about three things from a junior candidate: can you pull
and clean price/trade data, can you query it correctly and fast, and can you
turn it into a number a trader can act on (P&L, exposure, a signal). Every
exercise here maps to one of those.

## How to use this repo

1. Work through `python/` in order (01 → 05). Each file is a lesson with
   inline explanations plus runnable code. Run it with `python3 python/01_basics.py`.
2. After each lesson, do the matching file in `python/exercises/`. Try it
   yourself before looking at the solution at the bottom of the file.
3. Once you've done `python/01` through `python/03`, start `sql/` in order.
   These use a real SQLite database built from synthetic-but-realistic
   commodity price and trade data (see `data/`).
4. Work through `projects/` last, in order. These combine Python + SQL into
   small but complete tools, similar to what a junior analyst builds in the
   first few months on a desk.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Then generate the practice data and database (only needs to be done once):

```bash
python3 data/generate_sample_data.py
python3 sql/build_database.py
```

This creates `data/commodity_prices.csv` and `data/trading.db`, a SQLite
database with realistic price and trade tables you'll query throughout the
course.

## Curriculum map

### Python (`python/`)
| File | Topic | Commodity trading angle |
|---|---|---|
| `01_basics.py` | Variables, types, arithmetic | Converting units (barrels ↔ bbl/day), computing notional value |
| `02_data_structures.py` | Lists, dicts, tuples | Storing a book of positions, looking up contract specs |
| `03_functions_and_loops.py` | Functions, loops, conditionals | Writing a P&L calculator, flagging risk limit breaches |
| `04_pandas_intro.py` | pandas Series/DataFrame basics | Loading a CSV of daily settlement prices, computing returns |
| `05_dates_and_returns.py` | Dates, rolling windows, volatility | Rolling averages, historical volatility, correlation between commodities |

### SQL (`sql/`)
| File | Topic | Commodity trading angle |
|---|---|---|
| `01_create_tables.sql` | Schema design | `prices` and `trades` tables for a small commodity desk |
| `02_select_basics.sql` | SELECT, WHERE, ORDER BY | Finding trades above a size threshold, prices on a given date |
| `03_joins_and_aggregation.sql` | JOIN, GROUP BY, aggregates | Daily volume by commodity, average trade price per trader |
| `04_window_functions.sql` | Window functions | Running P&L, moving averages, day-over-day price change |

### Projects (`projects/`)
| Folder | What you build |
|---|---|
| `01_price_analysis/` | A Python script that loads settlement prices and reports moving averages, daily volatility, and correlation across WTI, Brent, natural gas, gold, and wheat |
| `02_trade_blotter/` | SQL queries against a simulated trade blotter: realized/unrealized P&L per trader, per commodity, and net position |
| `03_capstone_dashboard/` | Combine SQL (query the database) with Python (pandas) to build a one-file "morning report" summarizing positions, P&L, and price moves — the kind of report a junior analyst produces daily |

## Suggested pace

- **Weeks 1-2:** `python/01` – `python/03` + exercises
- **Week 3:** `python/04` – `python/05` + exercises
- **Weeks 4-5:** all of `sql/`
- **Weeks 6-7:** `projects/01` and `projects/02`
- **Week 8:** `projects/03` capstone, then extend it with your own ideas
  (e.g., add a new commodity, add a simple momentum signal, add risk limits)

## After this course

Good next steps for a commodity trading-focused role:
- Learn `pandas` more deeply (groupby, merge, pivot tables) — it's the
  day-to-day tool for a trading analyst.
- Practice SQL on a real database engine (PostgreSQL) — SQLite is great for
  learning but interviews often use Postgres/SQL Server syntax.
- Read up on the specific commodities you want to trade (contract specs,
  delivery mechanics, key supply/demand drivers, CFTC Commitment of Traders
  reports).
- Rebuild `projects/03_capstone_dashboard` using real market data (e.g. from
  a data vendor or public source) instead of the synthetic data here.
