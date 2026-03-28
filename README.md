# Binance Futures Testnet Trading Bot

A simplified Python application that places `MARKET` and `LIMIT` orders on the Binance Futures Testnet (USDT-M) using direct REST API calls.

## Features
- Complete encapsulation of API credentials.
- Handles both `MARKET` and `LIMIT` orders for `BUY` and `SELL` sides.
- Clean CLI built with `argparse`.
- Input validation (Symbol, Side, Order Type, Quantity, Price).
- Comprehensive error handling and unified logging (console and `bot.log`).
- No bulky third-party API wrapper (uses direct `requests`/`hmac` for optimal, lightweight control matching testnet specifically).

## Setup Steps

1. **Clone/extract the repository.**

2. **Create a virtual environment (Optional but Recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Requirements:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Credentials:**
   Copy `.env.example` to `.env` and paste your Binance Futures Testnet API Keys.
   ```bash
   cp .env.example .env
   ```
   Open `.env` and fill in:
   ```env
   BINANCE_TESTNET_API_KEY=your_api_key
   BINANCE_TESTNET_API_SECRET=your_api_secret
   ```

## Usage

Use `python cli.py` to run the bot. Here is the help menu:

```bash
python cli.py --help
```

### Place a MARKET Order
For a MARKET order, price is not required.
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a LIMIT Order
For a LIMIT order, price is mandatory.
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000
```

## Reviewing Logs
All responses, errors, and details are logged to both the console and a local `bot.log` file in the root directory. Submit `bot.log` as proof of execution after running your test orders!

## Assumptions
- The testnet base URL corresponds exclusively to `https://testnet.binancefuture.com`.
- Prices and Quantities adhere to standard lot sizes on Binance testnet, so no specialized step-size filters validation logic was added other than basic type/float checking.
- Uses explicit `hmac` SHA256 signature generation as prescribed in the direct Binance matching engine documentation.
