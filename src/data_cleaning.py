
import pandas as pd

df = pd.read_csv("data/ecommerce_sales.csv")
df.drop_duplicates(inplace=True)
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df.fillna(0, inplace=True)

print("Cleaned Dataset Preview")
print(df.head())

df.to_csv("data/cleaned_sales.csv", index=False)
