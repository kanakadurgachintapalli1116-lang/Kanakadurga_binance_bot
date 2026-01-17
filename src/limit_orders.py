# limit_orders.py

import sys
from binance.client import Client
from config import API_KEY, API_SECRET, TESTNET
from logger import logger
from utils import validate_symbol, validate_quantity

# Initialize Binance client
client = Client(API_KEY, API_SECRET, testnet=TESTNET)

# Read command line arguments
# Usage: python limit_orders.py BTCUSDT BUY 0.01 45000
if len(sys.argv) != 5:
    print("Usage: python limit_orders.py SYMBOL BUY/SELL QUANTITY PRICE")
    sys.exit(1)

symbol, side, qty, price = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]

try:
    # Validate inputs
    validate_symbol(symbol)
    validate_quantity(qty)

    # Place limit order
    order = client.futures_create_order(
        symbol=symbol,
        side=side.upper(),
        type="LIMIT",
        timeInForce="GTC", # Good Till Cancel
        quantity=qty,
        price=price
    )

    # Log and print success
    logger.info(f"Limit Order Success: {order}")
    print("Limit order placed successfully")

except Exception as e:
    # Log and print error
    logger.error(str(e))
    print("Error:", e)