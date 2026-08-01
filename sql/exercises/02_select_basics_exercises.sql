-- Exercises for Lesson 02 — SELECT, WHERE, ORDER BY, LIMIT
--
-- Write your query for each exercise below the prompt, then run it:
--     sqlite3 data/trading.db
--     (paste your query)
-- Solutions are at the bottom of this file (commented out with --).

-- EXERCISE 1
-- Find all natural gas ("NAT_GAS") price rows where the close was below
-- $2.50. Show trade_date and close, ordered by trade_date ascending.

-- YOUR QUERY HERE


-- EXERCISE 2
-- Find the 5 trades with the LARGEST notional value (quantity * price)
-- across the entire trades table, for any trader/symbol. Show trade_date,
-- symbol, trader, quantity, price, and the notional value.

-- YOUR QUERY HERE


-- EXERCISE 3
-- Find every trade made by trader 'M.CHEN' on gold ("GOLD") where the
-- side was 'BUY' and quantity was at least 100.

-- YOUR QUERY HERE


-- ===========================================================================
-- SOLUTIONS (uncomment a query to run it — remove the leading -- on each
-- line of the query you want to try)
-- ===========================================================================

-- Exercise 1 solution:
-- SELECT trade_date, close FROM prices
-- WHERE symbol = 'NAT_GAS' AND close < 2.50
-- ORDER BY trade_date;

-- Exercise 2 solution:
-- SELECT trade_date, symbol, trader, quantity, price,
--        (quantity * price) AS notional
-- FROM trades
-- ORDER BY notional DESC
-- LIMIT 5;

-- Exercise 3 solution:
-- SELECT trade_date, symbol, side, quantity, price
-- FROM trades
-- WHERE trader = 'M.CHEN' AND symbol = 'GOLD'
--   AND side = 'BUY' AND quantity >= 100
-- ORDER BY trade_date;
