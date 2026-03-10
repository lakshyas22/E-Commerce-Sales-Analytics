import os
os.makedirs("results", exist_ok=True)


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/cleaned_sales.csv")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.month

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("results/sales_trend.png")

plt.figure()
sns.barplot(x="Product_Category", y="Sales", data=df)
plt.title("Revenue by Category")
plt.xticks(rotation=45)
plt.savefig("results/revenue_by_category.png")

plt.figure()
sns.barplot(x="Region", y="Profit", data=df)
plt.title("Profit by Region")
plt.savefig("results/profit_by_region.png")

print("EDA completed.")
