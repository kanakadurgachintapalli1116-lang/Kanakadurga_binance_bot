import sys
import os
# Tell Python to look in parent folder (src) for config.py
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config import API_KEY, API_SECRET, TESTNET
from logger import logger
from binance.client import Client

client = Client(API_KEY, API_SECRET, testnet=TESTNET)

# Check command line arguments
if len(sys.argv) != 6:
    print("Usage: python stop_limit.py SYMBOL BUY/SELL QUANTITY STOP_PRICE LIMIT_PRICE")
    sys.exit(1)

symbol, side, qty, stop_price, limit_price = sys.argv[1:]

try:
    # Place Stop-Limit order
    order = client.futures_create_order(
        symbol=symbol,
        side=side.upper(),
        type="STOP",
        quantity=qty,
        stopPrice=stop_price,
        price=limit_price,
        timeInForce="GTC"
    )
    logger.info(f"Stop-Limit Order Success: {order}")
    print("Stop-limit order placed successfully")

except Exception as e:
    logger.error(str(e))
    print("Error:", e)