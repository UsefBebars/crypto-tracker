# fetch.py
# الملف ده بيجيب سعر البيتكوين والإيثريوم كل يوم من Coinbase
# ويحفظهم في ملف اسمه prices.csv

import csv
from datetime import datetime, timezone

import requests

# اللينك اللي بنجيب منه البيانات. {} مكان العملة
URL = "https://api.exchange.coinbase.com/products/{}/candles?granularity=86400"


def get_prices(product):
    # بنبعت طلب للموقع وبنستلم الرد
    data = requests.get(URL.format(product), timeout=60).json()
    prices = {}
    for row in data:
        # row[0] = التاريخ، row[4] = سعر الإغلاق
        day = datetime.fromtimestamp(row[0], tz=timezone.utc).date().isoformat()
        prices[day] = row[4]
    return prices


btc = get_prices("BTC-USD")
eth = get_prices("ETH-USD")

# بنجمع اليومين مع بعض في لستة واحدة
rows = []
for day in sorted(btc):
    if day in eth:
        rows.append([day, round(btc[day], 2), round(eth[day], 2)])

# بنكتب الملف
with open("prices.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["day", "btc", "eth"])
    writer.writerows(rows)

print("saved rows:", len(rows))
print("first day:", rows[0][0], "| last day:", rows[-1][0])
