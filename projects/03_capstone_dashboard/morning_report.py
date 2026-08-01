"""
Project 03 (Capstone) — Morning Desk Report

Combines SQL (query the database for trade/price facts) with Python/pandas
(shape the data, compute derived stats, format a readable report) into a
single script — the kind of "morning report" a junior commodity trading
analyst is often asked to build and maintain.

The report has three sections:
  1. Market snapshot — yesterday's close and day-over-day move per commodity
  2. Book snapshot — the desk's current net position and P&L per symbol
  3. Watch list — commodities that moved more than 2% in a single day this
     past week (something a trader would want flagged first thing)

Prerequisites:
    python3 data/generate_sample_data.py
    python3 sql/build_database.py

Run:
    python3 projects/03_capstone_dashboard/morning_report.py

Ideas for extending this yourself (good portfolio material):
  - Add a simple moving-average crossover signal per commodity
  - Add a risk limit check (flag any symbol where abs(net position) > X)
  - Export the report to a CSV or HTML file instead of just printing it
  - Pull in a 6th commodity and re-run everything unchanged
"""

import sqlite3
import sys

import pandas as pd

DB_PATH = "data/trading.db"


def get_connection():
    try:
        return sqlite3.connect(DB_PATH)
    except sqlite3.OperationalError as e:
        sys.exit(f"Could not open {DB_PATH}: {e}\n"
                  f"Run: python3 data/generate_sample_data.py && python3 sql/build_database.py")


def market_snapshot(conn) -> pd.DataFrame:
    """Yesterday's close and day-over-day % change, per commodity, using SQL
    window functions to do the date-over-date comparison."""
    query = """
        WITH ranked AS (
            SELECT
                symbol,
                trade_date,
                close,
                LAG(close) OVER (PARTITION BY symbol ORDER BY trade_date) AS prev_close,
                ROW_NUMBER() OVER (PARTITION BY symbol ORDER BY trade_date DESC) AS rn
            FROM prices
        )
        SELECT
            symbol,
            trade_date AS latest_date,
            close AS latest_close,
            ROUND((close - prev_close) / prev_close * 100, 2) AS pct_change
        FROM ranked
        WHERE rn = 1
        ORDER BY symbol
    """
    return pd.read_sql_query(query, conn)


def book_snapshot(conn) -> pd.DataFrame:
    """Net position and average entry price per symbol, across all traders,
    plus mark-to-market unrealized P&L versus the latest close."""
    query = """
        WITH net AS (
            SELECT
                symbol,
                SUM(CASE WHEN side = 'BUY' THEN quantity ELSE -quantity END) AS net_position,
                SUM(CASE WHEN side = 'BUY' THEN quantity * price ELSE -quantity * price END)
                    AS net_cash_flow
            FROM trades
            GROUP BY symbol
        ),
        latest AS (
            SELECT symbol, close AS latest_close
            FROM prices
            WHERE trade_date = (SELECT MAX(trade_date) FROM prices)
        )
        SELECT
            n.symbol,
            n.net_position,
            l.latest_close,
            ROUND(n.net_position * l.latest_close - n.net_cash_flow, 2) AS mark_to_market_pnl
        FROM net n
        JOIN latest l ON n.symbol = l.symbol
        ORDER BY n.symbol
    """
    return pd.read_sql_query(query, conn)


def watch_list(conn, threshold_pct: float = 2.0, lookback_days: int = 7) -> pd.DataFrame:
    """Commodities with a single-day move bigger than threshold_pct within
    the last lookback_days calendar days of data."""
    query = """
        WITH changes AS (
            SELECT
                symbol,
                trade_date,
                close,
                ROUND(
                    (close - LAG(close) OVER (PARTITION BY symbol ORDER BY trade_date))
                    / LAG(close) OVER (PARTITION BY symbol ORDER BY trade_date) * 100
                , 2) AS pct_change
            FROM prices
        )
        SELECT symbol, trade_date, close, pct_change
        FROM changes
        WHERE trade_date >= (SELECT date(MAX(trade_date), ?) FROM prices)
          AND ABS(pct_change) >= ?
        ORDER BY trade_date DESC
    """
    return pd.read_sql_query(query, conn, params=(f"-{lookback_days} days", threshold_pct))


def print_section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


if __name__ == "__main__":
    conn = get_connection()

    print_section("MORNING DESK REPORT — MARKET SNAPSHOT")
    market = market_snapshot(conn)
    print(market.to_string(index=False))

    print_section("MORNING DESK REPORT — BOOK SNAPSHOT (all traders combined)")
    book = book_snapshot(conn)
    print(book.to_string(index=False))
    total_pnl = book["mark_to_market_pnl"].sum()
    print(f"\nTotal mark-to-market P&L across the book: ${total_pnl:,.2f}")

    print_section("MORNING DESK REPORT — WATCH LIST (>2% single-day move, last 7 days)")
    watch = watch_list(conn)
    if watch.empty:
        print("No moves exceeding the threshold in the lookback window.")
    else:
        print(watch.to_string(index=False))

    conn.close()
