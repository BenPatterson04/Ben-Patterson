-- Project 02 — Trade Blotter P&L Queries
--
-- Realized P&L requires matching BUYs and SELLs for the same symbol and
-- trader. The simplest correct approach is average-cost accounting:
-- for each trader/symbol, track a running average entry price, and
-- realize P&L only on the portion of a SELL that closes an existing long
-- position (or a BUY that closes an existing short).
--
-- SQL alone (without recursive logic) makes true average-cost P&L awkward,
-- so this project splits the work:
--   - This file answers questions SQL is good at: exposure, notional
--     traded, and trade-level detail.
--   - trade_pnl.py does the average-cost P&L calculation in Python,
--     because it's inherently a running/stateful calculation — a great
--     illustration of "use SQL for what SQL is good at, use Python for
--     the rest."

-- 1. Current net position per trader per symbol (positive = net long,
--    negative = net short), as of the end of the data set.
SELECT
    trader,
    symbol,
    SUM(CASE WHEN side = 'BUY' THEN quantity ELSE -quantity END) AS net_position
FROM trades
GROUP BY trader, symbol
ORDER BY trader, symbol;

-- 2. Gross notional traded (dollar volume, regardless of side) per trader
--    — a common "how active is this trader" metric.
SELECT
    trader,
    ROUND(SUM(quantity * price), 2) AS gross_notional_traded,
    COUNT(*) AS num_trades
FROM trades
GROUP BY trader
ORDER BY gross_notional_traded DESC;

-- 3. Which symbol has the desk's biggest net exposure (in absolute value)
--    right now, combining all traders?
SELECT
    symbol,
    SUM(CASE WHEN side = 'BUY' THEN quantity ELSE -quantity END) AS net_position,
    ABS(SUM(CASE WHEN side = 'BUY' THEN quantity ELSE -quantity END)) AS abs_exposure
FROM trades
GROUP BY symbol
ORDER BY abs_exposure DESC;

-- 4. Trade count and average trade size by month — is activity trending up
--    or down over the year? (substr pulls 'YYYY-MM' out of 'YYYY-MM-DD')
SELECT
    substr(trade_date, 1, 7) AS month,
    COUNT(*) AS num_trades,
    ROUND(AVG(quantity), 1) AS avg_trade_size
FROM trades
GROUP BY month
ORDER BY month;
