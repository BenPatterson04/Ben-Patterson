-- Lesson 02 — SELECT, WHERE, ORDER BY, LIMIT
--
-- Run these one at a time against the database to see what each returns:
--     sqlite3 data/trading.db
--     (paste one query, press Enter)
--
-- Or run the whole file non-interactively:
--     sqlite3 data/trading.db < sql/02_select_basics.sql

-- 1. Select everything from a table (only ever do this on small tables —
--    on a real desk, `prices` could have millions of rows).
SELECT * FROM prices LIMIT 5;

-- 2. Select specific columns instead of *
SELECT trade_date, symbol, close FROM prices LIMIT 5;

-- 3. WHERE filters rows, just like an `if` condition in Python
SELECT trade_date, close FROM prices
WHERE symbol = 'WTI_CRUDE'
LIMIT 5;

-- 4. Numeric comparisons
SELECT trade_date, symbol, close FROM prices
WHERE symbol = 'GOLD' AND close > 2000
ORDER BY trade_date;

-- 5. ORDER BY — sort results. DESC = descending (highest first)
SELECT trade_date, close FROM prices
WHERE symbol = 'WTI_CRUDE'
ORDER BY close DESC
LIMIT 5;

-- 6. BETWEEN — a date range (dates are stored as text but sort correctly
--    because they're in YYYY-MM-DD format)
SELECT trade_date, symbol, close FROM prices
WHERE symbol = 'NAT_GAS'
  AND trade_date BETWEEN '2024-06-01' AND '2024-06-30'
ORDER BY trade_date;

-- 7. IN — match against a list of values (cleaner than many ORs)
SELECT trade_date, symbol, close FROM prices
WHERE symbol IN ('WTI_CRUDE', 'BRENT_CRUDE')
  AND trade_date = '2024-03-15';

-- 8. Trades: find every large SELL order (a risk/compliance-style query)
SELECT trade_id, trade_date, symbol, trader, quantity, price
FROM trades
WHERE side = 'SELL' AND quantity >= 250
ORDER BY quantity DESC
LIMIT 10;

-- 9. DISTINCT — unique values only. What symbols does this desk trade?
SELECT DISTINCT symbol FROM trades;

-- 10. Combine filtering + sorting + limiting: the 5 largest trades ever
--     placed by trader 'A.PATEL'
SELECT trade_date, symbol, side, quantity, price, (quantity * price) AS notional
FROM trades
WHERE trader = 'A.PATEL'
ORDER BY notional DESC
LIMIT 5;
