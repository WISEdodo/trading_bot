# Binance Futures Testnet Trading Bot

A simple Python command-line application that places MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M). Built with `requests` instead of heavy wrapper libraries to demonstrate proper HMAC-SHA256 signature generation and API interaction.

## Requirements

- Python 3.8+
- Active Binance Futures Testnet API Key and Secret

## Setup Instructions

1. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Keys**
   - Copy the `.env.example` file to a new file called `.env`.
   - Open `.env` and paste your Testnet API Key and API Secret inside.

## How to Run

Use the CLI to place orders. The syntax is:
`python cli.py <SYMBOL> <SIDE> <TYPE> <QUANTITY> [--price <PRICE>]`

### Examples

**1. Place a Market Order:**

```bash
python cli.py BTCUSDT BUY MARKET 0.005
```

**2. Place a Limit Order:**

```bash
python cli.py BTCUSDT SELL LIMIT 0.005 --price 80000
```

## Logs

All API requests, responses, and errors are automatically logged to `trading_bot.log`.
