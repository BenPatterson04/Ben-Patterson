-- Lesson 01 — Schema Design: CREATE TABLE
--
-- This is the same schema that sql/build_database.py already created in
-- data/trading.db (and loaded with a year of data). This file exists so you
-- can read and understand the CREATE TABLE syntax on its own. You do not
-- need to run this file — the database already exists.
--
-- If you ever want to rebuild the database from scratch, just re-run:
--     python3 sql/build_database.py
--
-- To open the database and try queries interactively:
--     sqlite3 data/trading.db
-- (or open data/trading.db in a free GUI tool like "DB Browser for SQLite")

-- -----------------------------------------------------------------------
-- prices: one row per (date, commodity) with that day's settlement data.
-- This is a "time series" table — very common in trading systems.
-- -----------------------------------------------------------------------
CREATE TABLE prices (
    trade_date TEXT NOT NULL,      -- e.g. '2024-01-02'
    symbol     TEXT NOT NULL,      -- e.g. 'WTI_CRUDE'
    unit       TEXT NOT NULL,      -- e.g. 'USD/bbl'
    open       REAL NOT NULL,
    high       REAL NOT NULL,
    low        REAL NOT NULL,
    close      REAL NOT NULL,
    volume     INTEGER NOT NULL,
    PRIMARY KEY (trade_date, symbol)   -- a (date, symbol) pair is unique
);

-- -----------------------------------------------------------------------
-- trades: one row per individual trade executed on the desk.
-- This is a "transaction" or "event" table — every fill gets its own row.
-- -----------------------------------------------------------------------
CREATE TABLE trades (
    trade_id   INTEGER PRIMARY KEY,     -- unique ID per trade
    trade_date TEXT NOT NULL,
    symbol     TEXT NOT NULL,
    trader     TEXT NOT NULL,
    side       TEXT NOT NULL CHECK (side IN ('BUY', 'SELL')),
    quantity   INTEGER NOT NULL,
    price      REAL NOT NULL
);

-- Indexes speed up lookups/filters on columns you query often. Without an
-- index, the database scans every row; with one, it can jump straight to
-- the matching rows (similar idea to an index at the back of a book).
CREATE INDEX idx_prices_symbol ON prices(symbol);
CREATE INDEX idx_trades_symbol ON trades(symbol);
CREATE INDEX idx_trades_trader ON trades(trader);

-- -----------------------------------------------------------------------
-- Why two separate tables instead of one big table?
-- -----------------------------------------------------------------------
-- `prices` describes the MARKET (what happened, independent of us).
-- `trades` describes OUR ACTIVITY (what we did in that market).
-- Keeping them separate mirrors how real trading systems are built: a
-- market data table (or feed) and a blotter/trade capture table, joined
-- together when you need to answer a question that spans both — e.g.
-- "what was our trade price versus the day's close?" (see Lesson 03).
