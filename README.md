# Simplified Trading Bot (Binance Futures Testnet USDT-M)

A clean, modular Python command-line utility to place Market and Limit orders on the Binance Futures Testnet (USDT-M). This project uses a separated client/API layer and a command/CLI layer with proper input validation, logging, and error handling.

## Project Structure

```text
trading_bot/
  bot/
    __init__.py
    client.py         # Binance client wrapper (REST calls & signature generation)
    orders.py         # Order placement orchestrator
    validators.py     # Command/CLI input validators
    logging_config.py # Centralized logging configuration (writes to trading_bot.log)
  cli.py              # CLI entry point (argparse parser)
  trading_bot.log     # Log file storing API requests, responses, and errors
  README.md           # Setup and usage guide
  requirements.txt    # Third-party dependencies
```

## Setup Instructions

### 1. Prerequisites
- Python 3.7 or higher installed on your system.

### 2. Installation
Navigate to the root directory `trading_bot` and install the required dependencies:
```bash
pip install -r requirements.txt
```

### 3. API Credentials (Optional)
If you wish to run orders against the actual live Binance Futures Testnet API:
1. Register/activate a testnet account on [Binance Futures Testnet](https://testnet.binancefuture.com).
2. Generate API credentials (API Key and Secret).
3. Create a `.env` file in the root directory `trading_bot` with the following variables:
   ```env
   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_api_secret
   ```

*Note: If no API credentials are provided or if the `--mock` flag is used, the application gracefully falls back to **Mock Mode** for demonstration and testing purposes.*

## How to Run Examples

### 1. Running a MARKET order (Mock Mode)
```bash
python3 cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01 --mock
```

### 2. Running a LIMIT order (Mock Mode)
```bash
python3 cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60500 --mock
```

### 3. Running a MARKET order (Live Testnet)
*(Requires `.env` file configuration)*
```bash
python3 cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### 4. Running a LIMIT order (Live Testnet)
*(Requires `.env` file configuration)*
```bash
python3 cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60500
```

## Assumptions & Design Choices

1. **Testnet URL**: The API calls are pointed specifically to `https://testnet.binancefuture.com` as requested.
2. **Signature Authentication**: We implemented custom HMAC-SHA256 signature calculation using Python's standard `hmac` and `hashlib` libraries, avoiding bloated trading SDKs while ensuring we follow standard Binance REST API specs.
3. **Graceful Fallbacks**: If API keys are missing, the bot defaults to the mock engine. This ensures the CLI is immediately runnable and testable out-of-the-box.
4. **Time in Force**: For LIMIT orders, `timeInForce` defaults to `GTC` (Good 'Til Cancelled).
5. **Logging**: All requests, inputs, API responses, and errors are written to both the standard output and `trading_bot.log`.
