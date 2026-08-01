-- Lesson 03 — JOIN, GROUP BY, and Aggregate Functions
--
-- This is where SQL starts doing things that are painful in plain Python:
-- combining two tables and summarizing large amounts of data in one query.

-- 1. JOIN — combine `trades` with `prices` to compare each trade's
--    execution price to that day's official close price. This tells you
--    whether a trader bought below/sold above the market close ("beat the
--    close") — a common execution-quality check on a desk.
SELECT
    t.trade_date,
    t.symbol,
    t.trader,
    t.side,
    t.price       AS exec_price,
    p.close       AS day_close,
    ROUND(t.price - p.close, 4) AS diff_vs_close
FROM trades t
JOIN prices p
    ON t.trade_date = p.trade_date
   AND t.symbol = p.symbol
WHERE t.symbol = 'WTI_CRUDE'
ORDER BY t.trade_date
LIMIT 10;

-- 2. GROUP BY — total traded quantity (volume) per commodity
SELECT symbol, SUM(quantity) AS total_quantity, COUNT(*) AS num_trades
FROM trades
GROUP BY symbol
ORDER BY total_quantity DESC;

-- 3. GROUP BY with multiple aggregate functions — average, min, max trade
--    price per trader per commodity
SELECT
    trader,
    symbol,
    COUNT(*)            AS num_trades,
    ROUND(AVG(price), 2) AS avg_price,
    MIN(price)          AS min_price,
    MAX(price)          AS max_price
FROM trades
GROUP BY trader, symbol
ORDER BY trader, symbol;

-- 4. HAVING — filter groups AFTER aggregation (WHERE filters rows before
--    grouping; HAVING filters the grouped results). Find traders who
--    placed more than 60 trades total.
SELECT trader, COUNT(*) AS num_trades
FROM trades
GROUP BY trader
HAVING COUNT(*) > 60
ORDER BY num_trades DESC;

-- 5. Daily total notional traded across the whole desk (all commodities),
--    for the first two weeks of the year
SELECT
    trade_date,
    ROUND(SUM(quantity * price), 2) AS total_notional,
    COUNT(*) AS num_trades
FROM trades
WHERE trade_date BETWEEN '2024-01-02' AND '2024-01-15'
GROUP BY trade_date
ORDER BY trade_date;

-- 6. LEFT JOIN — every price row, plus any matching trade (NULL if the desk
--    didn't trade that day/symbol). Useful for finding days with NO trading
--    activity, which a plain JOIN would silently hide.
SELECT p.trade_date, p.symbol, p.close, t.trade_id
FROM prices p
LEFT JOIN trades t
    ON p.trade_date = t.trade_date AND p.symbol = t.symbol
WHERE p.symbol = 'WHEAT' AND t.trade_id IS NULL
ORDER BY p.trade_date
LIMIT 10;
