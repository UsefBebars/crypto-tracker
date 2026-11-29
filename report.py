# report.py
# الملف ده بيقرأ من PostgreSQL ويطبع ملخص بسيط

import psycopg2

password = input("postgres password: ")

conn = psycopg2.connect(host="localhost", user="postgres", password=password, dbname="crypto")
cur = conn.cursor()

cur.execute("SELECT day, btc, eth FROM prices ORDER BY day")
rows = cur.fetchall()

cur.execute("SELECT max(btc), max(eth) FROM prices")
highs = cur.fetchone()

conn.close()

first = rows[0]
last = rows[-1]
print("from", first[0], "to", last[0])

for name, i in [("BTC", 1), ("ETH", 2)]:
    start = float(first[i])
    end = float(last[i])
    change = (end / start - 1) * 100
    high = float(highs[i - 1])
    print(name, "start", round(start, 2), "| end", round(end, 2), "| change", round(change, 1), "%", "| highest", round(high, 2))
