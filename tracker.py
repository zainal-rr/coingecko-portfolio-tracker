"""
CoinGecko Portfolio Tracker
============================
A command-line portfolio tracker that uses the CoinGecko public API
to display real-time crypto prices, portfolio value, and P&L.

Author: Zainal Jamal
API: CoinGecko (https://docs.coingecko.com)
"""

import requests
import json
import os
from datetime import datetime

# ─────────────────────────────────────────────
# CONFIGURATION — Edit your portfolio here
# ─────────────────────────────────────────────
PORTFOLIO = {
    "bitcoin":  {"symbol": "BTC", "amount": 0.05,  "avg_buy_price": 60000},
    "ethereum": {"symbol": "ETH", "amount": 1.2,   "avg_buy_price": 3000},
    "solana":   {"symbol": "SOL", "amount": 10,    "avg_buy_price": 150},
    "chainlink":{"symbol": "LINK","amount": 50,    "avg_buy_price": 15},
}

CURRENCY = "usd"
COINGECKO_BASE = "https://api.coingecko.com/api/v3"

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def fetch_prices(coin_ids: list[str]) -> dict:
    """
    Calls the CoinGecko /simple/price endpoint.
    Returns a dict: { coin_id: { "usd": price, "usd_24h_change": pct } }

    Endpoint: GET /simple/price
    Docs: https://docs.coingecko.com/reference/simple-price
    """
    ids = ",".join(coin_ids)
    url = f"{COINGECKO_BASE}/simple/price"
    params = {
        "ids": ids,
        "vs_currencies": CURRENCY,
        "include_24hr_change": "true",
        "include_market_cap": "true",
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def fetch_global_data() -> dict:
    """
    Calls the CoinGecko /global endpoint for market overview.
    Returns total market cap, BTC dominance, active cryptocurrencies.

    Endpoint: GET /global
    Docs: https://docs.coingecko.com/reference/global
    """
    url = f"{COINGECKO_BASE}/global"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json().get("data", {})


def format_currency(value: float) -> str:
    """Format a number as USD currency string."""
    return f"${value:,.2f}"


def format_pct(value: float) -> str:
    """Format a percentage with color indicator."""
    arrow = "▲" if value >= 0 else "▼"
    sign = "+" if value >= 0 else ""
    return f"{arrow} {sign}{value:.2f}%"


def print_separator(char="─", width=70):
    print(char * width)


# ─────────────────────────────────────────────
# DISPLAY
# ─────────────────────────────────────────────

def display_global_market(data: dict):
    """Print global crypto market overview."""
    total_mcap = data.get("total_market_cap", {}).get("usd", 0)
    total_vol  = data.get("total_volume", {}).get("usd", 0)
    btc_dom    = data.get("market_cap_percentage", {}).get("btc", 0)
    active     = data.get("active_cryptocurrencies", 0)
    mcap_change = data.get("market_cap_change_percentage_24h_usd", 0)

    print_separator("═")
    print("  🌐  GLOBAL CRYPTO MARKET OVERVIEW")
    print_separator("═")
    print(f"  Total Market Cap  : {format_currency(total_mcap)}")
    print(f"  24h Market Change : {format_pct(mcap_change)}")
    print(f"  24h Volume        : {format_currency(total_vol)}")
    print(f"  BTC Dominance     : {btc_dom:.1f}%")
    print(f"  Active Assets     : {active:,}")
    print_separator()


def display_portfolio(prices: dict):
    """Print per-coin holdings, current value, and P&L."""

    total_value     = 0.0
    total_cost      = 0.0
    total_pnl       = 0.0

    print(f"\n  📊  YOUR PORTFOLIO  —  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print_separator("═")
    print(f"  {'Coin':<10} {'Held':>8} {'Buy Price':>12} {'Now':>12} {'Value':>12} {'P&L':>12} {'24h':>10}")
    print_separator()

    for coin_id, info in PORTFOLIO.items():
        symbol      = info["symbol"]
        amount      = info["amount"]
        avg_buy     = info["avg_buy_price"]
        price_data  = prices.get(coin_id, {})
        current     = price_data.get("usd", 0)
        change_24h  = price_data.get("usd_24h_change", 0)

        value   = current * amount
        cost    = avg_buy * amount
        pnl     = value - cost
        pnl_pct = ((current - avg_buy) / avg_buy * 100) if avg_buy > 0 else 0

        total_value += value
        total_cost  += cost
        total_pnl   += pnl

        pnl_str    = f"{'+' if pnl >= 0 else ''}{format_currency(pnl)}"
        change_str = format_pct(change_24h)

        print(
            f"  {symbol:<10} {amount:>8.4f} "
            f"{format_currency(avg_buy):>12} "
            f"{format_currency(current):>12} "
            f"{format_currency(value):>12} "
            f"{pnl_str:>12} "
            f"{change_str:>10}"
        )

    print_separator()
    total_pnl_pct = ((total_value - total_cost) / total_cost * 100) if total_cost > 0 else 0
    print(f"  {'TOTAL':<10} {'':>8} {'':>12} {'':>12} {format_currency(total_value):>12} {('+' if total_pnl >= 0 else '') + format_currency(total_pnl):>12} {format_pct(total_pnl_pct):>10}")
    print_separator("═")
    print(f"\n  💰 Total Invested  : {format_currency(total_cost)}")
    print(f"  💼 Portfolio Value : {format_currency(total_value)}")
    print(f"  📈 Total P&L       : {('+' if total_pnl >= 0 else '') + format_currency(total_pnl)} ({format_pct(total_pnl_pct)})")
    print_separator("═")


def display_allocation(prices: dict):
    """Print portfolio allocation as a simple bar chart."""
    print("\n  🥧  ALLOCATION BREAKDOWN")
    print_separator()

    holdings = []
    total = 0.0
    for coin_id, info in PORTFOLIO.items():
        price   = prices.get(coin_id, {}).get("usd", 0)
        value   = price * info["amount"]
        holdings.append((info["symbol"], value))
        total  += value

    for symbol, value in sorted(holdings, key=lambda x: x[1], reverse=True):
        pct  = (value / total * 100) if total > 0 else 0
        bar  = "█" * int(pct / 2)
        print(f"  {symbol:<6} {format_currency(value):>12}  {pct:5.1f}%  {bar}")

    print_separator()


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def main():
    print("\n  Fetching data from CoinGecko API...\n")

    try:
        coin_ids   = list(PORTFOLIO.keys())
        prices     = fetch_prices(coin_ids)
        global_data = fetch_global_data()

        display_global_market(global_data)
        display_portfolio(prices)
        display_allocation(prices)

        print("\n  Data source: CoinGecko Public API (https://www.coingecko.com)")
        print("  Tip: Edit PORTFOLIO dict in tracker.py to add your real holdings.\n")

    except requests.exceptions.ConnectionError:
        print("  ❌ Network error. Check your internet connection.")
    except requests.exceptions.HTTPError as e:
        print(f"  ❌ API error: {e}")
    except Exception as e:
        print(f"  ❌ Unexpected error: {e}")


if __name__ == "__main__":
    main()
