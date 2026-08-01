"""
Project 01 — Commodity Price Analysis

A small but complete analysis script: load a year of settlement prices for
five commodities, and report the kind of numbers a junior analyst would put
in a morning market update.

Prerequisites:
    python3 data/generate_sample_data.py

Run:
    python3 projects/01_price_analysis/analyze_commodity_prices.py
"""

import pandas as pd

TRADING_DAYS_PER_YEAR = 252


def load_prices(path="data/commodity_prices.csv"):
    df = pd.read_csv(path, parse_dates=["trade_date"])
    return df.pivot(index="trade_date", columns="symbol", values="close").sort_index()


def summarize(close_prices: pd.DataFrame) -> pd.DataFrame:
    """One row per commodity: latest close, YTD return, annualized vol,
    and where the price sits relative to its 20-day moving average."""
    returns = close_prices.pct_change()
    latest = close_prices.iloc[-1]
    first = close_prices.iloc[0]
    ytd_return_pct = (latest / first - 1) * 100
    ann_vol_pct = returns.std() * (TRADING_DAYS_PER_YEAR ** 0.5) * 100

    ma_20 = close_prices.rolling(20).mean().iloc[-1]
    pct_vs_ma20 = (latest / ma_20 - 1) * 100

    summary = pd.DataFrame({
        "latest_close": latest.round(2),
        "ytd_return_pct": ytd_return_pct.round(2),
        "annualized_vol_pct": ann_vol_pct.round(1),
        "pct_vs_20d_ma": pct_vs_ma20.round(2),
    })
    return summary


def biggest_moves(close_prices: pd.DataFrame, symbol: str, n: int = 3):
    """The n largest single-day gains and losses for one commodity."""
    returns = close_prices[symbol].pct_change() * 100
    gains = returns.nlargest(n)
    losses = returns.nsmallest(n)
    return gains, losses


def correlation_report(close_prices: pd.DataFrame):
    returns = close_prices.pct_change()
    return returns.corr().round(2)


if __name__ == "__main__":
    close_prices = load_prices()

    print("=" * 70)
    print("COMMODITY MARKET SUMMARY")
    print("=" * 70)
    summary = summarize(close_prices)
    print(summary)

    print("\n" + "=" * 70)
    print("BIGGEST SINGLE-DAY MOVES — WTI CRUDE")
    print("=" * 70)
    gains, losses = biggest_moves(close_prices, "WTI_CRUDE")
    print("Top gains (%):")
    print(gains.round(2))
    print("\nTop losses (%):")
    print(losses.round(2))

    print("\n" + "=" * 70)
    print("CORRELATION OF DAILY RETURNS")
    print("=" * 70)
    print(correlation_report(close_prices))

    print("\n" + "=" * 70)
    print("TAKEAWAY")
    print("=" * 70)
    most_volatile = summary["annualized_vol_pct"].idxmax()
    best_performer = summary["ytd_return_pct"].idxmax()
    print(f"Most volatile commodity YTD: {most_volatile} "
          f"({summary.loc[most_volatile, 'annualized_vol_pct']}% annualized vol)")
    print(f"Best YTD performer: {best_performer} "
          f"({summary.loc[best_performer, 'ytd_return_pct']}% return)")
