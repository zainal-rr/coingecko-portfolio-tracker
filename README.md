# 📊 CoinGecko Portfolio Tracker

A command-line crypto portfolio tracker powered by the [CoinGecko Public API](https://docs.coingecko.com).

Built to understand the CoinGecko developer experience from an API integration perspective — tracking real-time prices, portfolio P&L, and market data with zero dependencies beyond `requests`.

---

## Features

- **Real-time prices** via CoinGecko `/simple/price` endpoint
- **P&L tracking** — compares current price vs. your average buy price
- **24h price change** for each asset
- **Global market overview** — total market cap, BTC dominance, 24h volume
- **Allocation breakdown** with visual bar chart
- Clean terminal output, no external UI libraries needed

---

## How It Works

```
Your portfolio config
       ↓
GET /simple/price  ──→  CoinGecko API  ──→  Price data (USD, 24h change, market cap)
GET /global        ──→  CoinGecko API  ──→  Global market stats
       ↓
Calculate value, P&L, allocation
       ↓
Render terminal dashboard
```

### API Endpoints Used

| Endpoint | Purpose | Docs |
|----------|---------|------|
| `GET /simple/price` | Current prices + 24h change | [Link](https://docs.coingecko.com/reference/simple-price) |
| `GET /global` | Global market cap, BTC dominance | [Link](https://docs.coingecko.com/reference/global) |

---

## Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/zainal-rr/coingecko-portfolio-tracker.git
cd coingecko-portfolio-tracker
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure your portfolio
Open `tracker.py` and edit the `PORTFOLIO` dictionary:

```python
PORTFOLIO = {
    "bitcoin":  {"symbol": "BTC", "amount": 0.05,  "avg_buy_price": 60000},
    "ethereum": {"symbol": "ETH", "amount": 1.2,   "avg_buy_price": 3000},
    "solana":   {"symbol": "SOL", "amount": 10,    "avg_buy_price": 150},
}
```

- `amount` — how many coins you hold
- `avg_buy_price` — your average cost per coin in USD
- The key (e.g. `"bitcoin"`) must match the CoinGecko coin ID

> Find a coin's ID at: https://api.coingecko.com/api/v3/coins/list

### 4. Run
```bash
python3 tracker.py
```

---

## Sample Output

```
  Fetching data from CoinGecko API...

══════════════════════════════════════════════════════════════════════
  🌐  GLOBAL CRYPTO MARKET OVERVIEW
══════════════════════════════════════════════════════════════════════
  Total Market Cap  : $2,450,000,000,000
  24h Market Change : ▲ +1.23%
  24h Volume        : $98,000,000,000
  BTC Dominance     : 52.4%
  Active Assets     : 14,215

  📊  YOUR PORTFOLIO  —  2026-03-20 19:00:00
══════════════════════════════════════════════════════════════════════
  Coin        Held    Buy Price          Now        Value          P&L        24h
──────────────────────────────────────────────────────────────────────
  BTC       0.0500   $60,000.00   $85,000.00    $4,250.00   +$1,250.00  ▲ +2.10%
  ETH       1.2000    $3,000.00    $3,800.00    $4,560.00     +$960.00  ▲ +1.50%
  ...
```

---

## Why This Project?

I built this while preparing for a Solutions Engineer role focused on API products. The goal was to understand the CoinGecko developer experience firsthand — how the API is structured, what the rate limits look like, and how clients typically integrate price data into their applications.

Key learnings:
- CoinGecko's free tier uses polling (REST), not streaming — for real-time tickers, the Pro/Enterprise tier offers WebSocket feeds
- The `/simple/price` endpoint is highly versatile and the most commonly used by developers
- Rate limiting on the free tier encourages good API design practices (caching, batching coin IDs)

---

## Extending This Project

Ideas to take it further:
- Add a WebSocket price feed (requires CoinGecko Pro API key)
- Export portfolio history to CSV for backtesting
- Add price alerts via Telegram bot
- Build a Streamlit web UI on top of the same API calls
- Track DeFi protocol TVL using `/defi` endpoint

---

## Tech Stack

- **Language:** Python 3.9+
- **HTTP client:** `requests`
- **API:** [CoinGecko API v3](https://docs.coingecko.com)
- **No API key required** for basic usage (free public tier)

---

## Resources

- [CoinGecko API Docs](https://docs.coingecko.com)
- [CoinGecko API Pricing](https://www.coingecko.com/en/api/pricing)
- [Find Coin IDs](https://api.coingecko.com/api/v3/coins/list)
- [GeckoTerminal](https://www.geckoterminal.com) — on-chain DEX analytics

---

*Built by [Zainal Jamal](https://github.com/zainal-rr)*
