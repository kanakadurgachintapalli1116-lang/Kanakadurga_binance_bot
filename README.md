\# Binance Futures Trading Bot



\## Overview

This is a Python CLI-based trading bot for Binance USDT-M Futures. 

It supports:

\- Market Orders

\- Limit Orders

\- Stop-Limit Orders (Bonus)

\- Logging and input validation



\## Folder Structure



Kanakadurga\_binance\_bot/

|

├── src/

│ ├── config.py

│ ├── logger.py

│ ├── utils.py

│ ├── market\_orders.py

│ ├── limit\_orders.py

│ └── advanced/

│ └── stop\_limit.py

├── bot.log

├── README.md

└── report.pdf



\## Setup Instructions



1\. Install Python 3.11 or higher

2\. Install dependencies:

&nbsp;  pip install python-binance python-dotenv

3\. Add your Binance Testnet API key and secret in src/config.py

4\. Make sure TESTNET = True (for safe testing)



\## How to Run



\### Market Order

python src/market\_orders.py BTCUSDT BUY 0.01



\### Limit Order

python src/limit\_orders.py BTCUSDT BUY 0.01 45000



\### Stop-Limit Order

python src/advanced/stop\_limit.py BTCUSDT BUY 0.01 95500 95450



\## Logging

All actions and errors are logged in bot.log

