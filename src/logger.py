# logger.py
import logging

logging.basicConfig(
    filename="bot.log", # Log file name
    level=logging.INFO, # Record all info and errors
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger()