# market_orders.py

import sys
from binance.client import Client
from config import API_KEY, API_SECRET, TESTNET
from logger import logger
from utils import validate_symbol, validate_quantity

# Initialize Binance client
client = Client(API_KEY, API_SECRET, testnet=TESTNET)

# Read arguments from command line
# Usage: python market_orders.py BTCUSDT BUY 0.01
if len(sys.argv) != 4:
    print("Usage: python market_orders.py SYMBOL BUY/SELL QUANTITY")
    sys.exit(1)

symbol, side, qty = sys.argv[1], sys.argv[2], sys.argv[3]

try:
    # Validate inputs
    validate_symbol(symbol)
    validate_quantity(qty)

    # Place market order
    order = client.futures_create_order(
        symbol=symbol,
        side=side.upper(),
        type="MARKET",
        quantity=qty
    )

    # Log and print success
    logger.info(f"Market Order Success: {order}")
    print("Market order placed successfully")

except Exception as e:
    # Log and print error
    logger.error(str(e))
    print("Error:", e)
