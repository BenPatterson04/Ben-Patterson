-- Exercises for Lesson 03 — JOIN, GROUP BY, Aggregates
-- Solutions are at the bottom (commented out with --).

-- EXERCISE 1
-- For each commodity (symbol), find the total number of trades and the
-- average trade quantity. Order by total number of trades, highest first.

-- YOUR QUERY HERE


-- EXERCISE 2
-- Join trades to prices to find every WHEAT trade where the execution
-- price (t.price) was MORE than $0.03 above that day's close price
-- (p.close) — i.e. the desk paid up relative to the market.
-- Show trade_date, trader, price (exec), close, and the difference.

-- YOUR QUERY HERE


-- EXERCISE 3
-- Using GROUP BY and HAVING: find which (trader, symbol) combinations had
-- an average trade price greater than $100 (this will only catch gold and
-- some crude trades, given our price ranges).

-- YOUR QUERY HERE


-- ===========================================================================
-- SOLUTIONS
-- ===========================================================================

-- Exercise 1 solution:
-- SELECT symbol, COUNT(*) AS num_trades, ROUND(AVG(quantity), 1) AS avg_qty
-- FROM trades
-- GROUP BY symbol
-- ORDER BY num_trades DESC;

-- Exercise 2 solution:
-- SELECT t.trade_date, t.trader, t.price AS exec_price, p.close,
--        ROUND(t.price - p.close, 4) AS diff
-- FROM trades t
-- JOIN prices p ON t.trade_date = p.trade_date AND t.symbol = p.symbol
-- WHERE t.symbol = 'WHEAT' AND (t.price - p.close) > 0.03
-- ORDER BY diff DESC;

-- Exercise 3 solution:
-- SELECT trader, symbol, ROUND(AVG(price), 2) AS avg_price
-- FROM trades
-- GROUP BY trader, symbol
-- HAVING AVG(price) > 100
-- ORDER BY avg_price DESC;
