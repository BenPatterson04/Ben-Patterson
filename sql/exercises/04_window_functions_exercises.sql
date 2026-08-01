-- Exercises for Lesson 04 — Window Functions
-- Solutions are at the bottom (commented out with --).

-- EXERCISE 1
-- Compute a 10-day moving average of the close price for BRENT_CRUDE
-- (similar to the WTI 5-day and GOLD examples in the lesson, but 10 days
-- and for Brent).

-- YOUR QUERY HERE


-- EXERCISE 2
-- Using LAG(), find the 3 single biggest ONE-DAY PERCENT DROPS in WHEAT
-- closing price across the whole year (most negative pct_change first).
-- Hint: reuse the pct_change pattern from the lesson, then wrap it in a
-- subquery so you can ORDER BY pct_change on the *result*.

-- YOUR QUERY HERE


-- EXERCISE 3
-- For trader 'R.GARCIA', compute their running (cumulative) total
-- notional traded (quantity * price, ignoring BUY/SELL sign — just the
-- raw dollar amount traded) ordered by trade_date. This answers "how much
-- dollar volume has this trader traded so far this year, as of each day?"

-- YOUR QUERY HERE


-- ===========================================================================
-- SOLUTIONS
-- ===========================================================================

-- Exercise 1 solution:
-- SELECT
--     trade_date,
--     close,
--     ROUND(AVG(close) OVER (
--         ORDER BY trade_date
--         ROWS BETWEEN 9 PRECEDING AND CURRENT ROW
--     ), 2) AS ma_10
-- FROM prices
-- WHERE symbol = 'BRENT_CRUDE'
-- ORDER BY trade_date;

-- Exercise 2 solution:
-- SELECT trade_date, close, pct_change FROM (
--     SELECT
--         trade_date,
--         close,
--         ROUND(
--             (close - LAG(close) OVER (ORDER BY trade_date))
--             / LAG(close) OVER (ORDER BY trade_date) * 100
--         , 2) AS pct_change
--     FROM prices
--     WHERE symbol = 'WHEAT'
-- )
-- WHERE pct_change IS NOT NULL
-- ORDER BY pct_change ASC
-- LIMIT 3;

-- Exercise 3 solution:
-- SELECT
--     trade_date,
--     trade_id,
--     symbol,
--     quantity * price AS notional,
--     SUM(quantity * price) OVER (
--         ORDER BY trade_date, trade_id
--     ) AS running_notional
-- FROM trades
-- WHERE trader = 'R.GARCIA'
-- ORDER BY trade_date, trade_id;
