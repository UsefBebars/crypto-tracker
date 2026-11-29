# load.py
# الملف ده بيقرأ prices.csv ويحط الأرقام في PostgreSQL
# وبيعمل الداتابيز لو مش موجودة، فمش محتاج psql

import csv

import psycopg2

# بيسألك باسورد postgres عشان ميتكتبش جوه الملف
password = input("postgres password: ")
db = "crypto"

# 1) نعمل الداتابيز لو مش موجودة
conn = psycopg2.connect(host="localhost", user="postgres", password=password, dbname="postgres")
conn.autocommit = True
cur = conn.cursor()
cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db,))
if cur.fetchone() is None:
    cur.execute("CREATE DATABASE " + db)
conn.close()

# 2) نفتح الداتابيز ونعمل الجدول ونحط الأرقام
conn = psycopg2.connect(host="localhost", user="postgres", password=password, dbname=db)
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS prices (day date PRIMARY KEY, btc numeric, eth numeric); TRUNCATE prices;")

with open("prices.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute(
            "INSERT INTO prices (day, btc, eth) VALUES (%s, %s, %s)",
            (row["day"], row["btc"], row["eth"]),
        )

conn.commit()
cur.execute("SELECT count(*) FROM prices")
print("rows in table:", cur.fetchone()[0])
conn.close()
