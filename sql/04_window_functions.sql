-- Lesson 04 — Window Functions
--
-- Window functions let you compute things "across rows" (like a running
-- total, a moving average, or "the previous row's value") WITHOUT
-- collapsing your result into one row per group the way GROUP BY does.
-- This is the SQL feature that shows up constantly in trading/risk work:
-- running P&L, moving averages, rank-the-biggest-trade, etc.

-- 1. LAG() — get the previous row's value. Compute day-over-day price
--    change for WTI crude (the SQL equivalent of python/exercises 03,
--    exercise 3).
SELECT
    trade_date,
    close,
    LAG(close) OVER (ORDER BY trade_date) AS prev_close,
    ROUND(close - LAG(close) OVER (ORDER BY trade_date), 4) AS change,
    ROUND(
        (close - LAG(close) OVER (ORDER BY trade_date))
        / LAG(close) OVER (ORDER BY trade_date) * 100
    , 2) AS pct_change
FROM prices
WHERE symbol = 'WTI_CRUDE'
ORDER BY trade_date
LIMIT 10;

-- 2. Moving average with a window frame — 5-day moving average of the
--    close price. "ROWS BETWEEN 4 PRECEDING AND CURRENT ROW" means
--    "this row plus the 4 before it" = 5 rows total.
SELECT
    trade_date,
    close,
    ROUND(AVG(close) OVER (
        ORDER BY trade_date
        ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
    ), 2) AS ma_5
FROM prices
WHERE symbol = 'GOLD'
ORDER BY trade_date
LIMIT 10;

-- 3. Running (cumulative) P&L per trader — using a signed notional
--    (BUY = -cash out, SELL = +cash in is one way to think about it, but
--    here we just track signed exposure value for simplicity: BUY is
--    positive quantity*price, SELL is negative, and running total shows
--    cumulative traded value over time per trader).
SELECT
    trader,
    trade_date,
    trade_id,
    side,
    quantity,
    price,
    CASE WHEN side = 'BUY' THEN quantity * price ELSE -quantity * price END AS signed_value,
    SUM(CASE WHEN side = 'BUY' THEN quantity * price ELSE -quantity * price END)
        OVER (PARTITION BY trader ORDER BY trade_date, trade_id) AS running_total
FROM trades
WHERE trader = 'J.SMITH' AND symbol = 'WTI_CRUDE'
ORDER BY trade_date, trade_id;

-- 4. RANK() — rank each commodity's daily closes to find the single
--    highest-ever close per commodity (top rank = 1)
SELECT symbol, trade_date, close, rnk
FROM (
    SELECT
        symbol,
        trade_date,
        close,
        RANK() OVER (PARTITION BY symbol ORDER BY close DESC) AS rnk
    FROM prices
)
WHERE rnk = 1
ORDER BY symbol;

-- 5. PARTITION BY — 10-day moving average computed SEPARATELY for each
--    commodity in one query (this is the SQL equivalent of pandas'
--    groupby + rolling from python/05_dates_and_returns.py)
SELECT
    symbol,
    trade_date,
    close,
    ROUND(AVG(close) OVER (
        PARTITION BY symbol
        ORDER BY trade_date
        ROWS BETWEEN 9 PRECEDING AND CURRENT ROW
    ), 2) AS ma_10
FROM prices
ORDER BY symbol, trade_date
LIMIT 15;
