"""Simulates the raw Kaspi seller order log (NOT real Kaspi data). Seed 42.
Real anchor: Kaspi.kz FY2025 results, general-goods e-commerce average purchase about 12,400 KZT
(66% of 3.2 trn KZT GMV / (184.7 mln - 15.0 mln e-Grocery purchases)). All order-level values and seller IDs are simulated assumptions, not observed Kaspi records."""
import numpy as np
import pandas as pd
rng = np.random.default_rng(42)
# category: share, median order KZT, median weight kg, RU name
C = {"Phone accessories":(.17,4200,.25,"Аксессуары"),"Beauty and health":(.15,5800,.5,"Красота и здоровье"),
"Home goods":(.15,8000,1.8,"Товары для дома"),"Clothing":(.14,9500,.7,"Одежда"),"Kids goods":(.10,8500,1.5,"Детские товары"),
"Auto goods":(.08,10500,2.5,"Автотовары"),"Food":(.07,5000,2.0,"Продукты питания"),"Sports":(.06,12000,3.0,"Спорт"),
"Appliances":(.05,38000,6.0,"Бытовая техника"),"Furniture":(.03,35000,22.0,"Мебель")}
names=list(C); p=np.array([C[c][0] for c in names])
def period(year,n):
    cat=rng.choice(names,n,p=p/p.sum())
    value=np.array([rng.lognormal(np.log(C[c][1]),.75) for c in cat]).round(-1).clip(300)
    weight=np.array([rng.lognormal(np.log(C[c][2]),.7) for c in cat]).round(2).clip(.05,120)
    days=pd.date_range(f"{year}-02-03",f"{year}-06-30")
    return pd.DataFrame({"order_date":rng.choice(days,n),"seller_id":[f"S{i:03d}" for i in rng.integers(1,121,n)],
      "category":cat,"delivery_type":rng.choice(["City","Kazakhstan","Express"],n,p=[.55,.35,.10]),
      "order_value":value,"weight":weight,"cogs_kzt":(value*rng.normal(.68,.07,n).clip(.45,.88)).round(),
      "packaging_kzt":rng.integers(50,201,n)})
df=pd.concat([period(2025,3200),period(2026,3200)],ignore_index=True)
df.insert(0,"order_id",[f"O{i:05d}" for i in range(1,len(df)+1)])
n=len(df); pick=lambda share: rng.choice(n,int(n*share),replace=False)
# Intentionally introduce data-quality issues for the cleaning exercise.
df["order_date"]=pd.to_datetime(df.order_date).dt.strftime("%Y-%m-%d")
for c in ("category","order_value","weight","cogs_kzt","order_date"): df[c]=df[c].astype(object)
for i in pick(.20): df.at[i,"order_date"]=pd.to_datetime(df.at[i,"order_date"]).strftime("%d.%m.%Y")
for i in pick(.30): df.at[i,"category"]=C[df.at[i,"category"]][3]
for i in pick(.15): df.at[i,"order_value"]=f"{int(df.at[i,'order_value']):,} ₸".replace(","," ")
for i in pick(.10): df.at[i,"weight"]=f"{int(round(float(df.at[i,'weight'])*1000))} g"
for i in pick(.04): df.at[i,"weight"]=""
for i in pick(.004): df.at[i,"weight"]=999
for i in pick(.004): df.at[i,"order_value"]=-1
for i in pick(.01): df.at[i,"cogs_kzt"]=""
df=pd.concat([df,df.sample(150,random_state=1)]).sample(frac=1,random_state=2)
df.to_csv("data_raw.csv", index=False, encoding="utf-8")
print(f"Generated {len(df):,} simulated rows in data_raw.csv")
