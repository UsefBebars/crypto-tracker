# Crypto Tracker

I built this small project to practice a real data pipeline: API -> CSV -> PostgreSQL -> report -> chart.
`fetch.py` pulls daily BTC and ETH prices from Coinbase (no API key). `load.py` creates a PostgreSQL database called `crypto` and loads the prices into a `prices` table. `report.py` reads the table and prints the change over the year. `chart.py` reads the same table with pandas and draws the two coins with seaborn, saving `chart.png`.
Run it with: `py fetch.py`, then `py load.py`, `py report.py`, `py chart.py` (the last three ask for your postgres password).
Plain Python only: requests, psycopg2, pandas, seaborn, and the standard library.
