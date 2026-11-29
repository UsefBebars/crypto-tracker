# chart.py
# الملف ده بيقرأ الأرقام من PostgreSQL بـ pandas ويرسمها بـ seaborn
# ويحفظ الرسمة في ملف اسمه chart.png

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import psycopg2

# بيسألك باسورد postgres زي load.py و report.py
password = input("postgres password: ")

conn = psycopg2.connect(host="localhost", user="postgres", password=password, dbname="crypto")

# بنقرأ الجدول كله في DataFrame (جدول بايثون)
df = pd.read_sql("SELECT day, btc, eth FROM prices ORDER BY day", conn)
conn.close()

# بنحوّل عمود التاريخ من نص لتاريخ حقيقي
df["day"] = pd.to_datetime(df["day"])

# بنحسب التغيير بالنسبة المئوية من أول يوم لكل عملة
df["btc_pct"] = (df["btc"] / df["btc"].iloc[0] - 1) * 100
df["eth_pct"] = (df["eth"] / df["eth"].iloc[0] - 1) * 100

# seaborn بيحب الشكل الطويل: عمود للعملة وعمود للرقم
long = df.melt(id_vars="day", value_vars=["btc_pct", "eth_pct"],
               var_name="coin", value_name="change")
long["coin"] = long["coin"].map({"btc_pct": "BTC", "eth_pct": "ETH"})

sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))

# الرسمة الأولى: خطين، التغيير % مع الوقت
sns.lineplot(data=long, x="day", y="change", hue="coin", ax=axes[0])
axes[0].set_title("Change from first day (%)")
axes[0].set_xlabel("day")
axes[0].set_ylabel("change %")
axes[0].legend(title="")

# الرسمة التانية: بار لكل عملة بنسبة التغيير الكلية
total = pd.DataFrame({"coin": ["BTC", "ETH"],
                      "change": [df["btc_pct"].iloc[-1], df["eth_pct"].iloc[-1]]})
sns.barplot(data=total, x="coin", y="change", hue="coin", legend=False, ax=axes[1])
axes[1].set_title("Total change (%)")
axes[1].set_ylabel("change %")

plt.tight_layout()
plt.savefig("chart.png", dpi=150)
print("saved chart.png")
print("rows:", len(df))
