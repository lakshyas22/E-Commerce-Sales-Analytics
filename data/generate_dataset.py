
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

regions = ["North", "South", "East", "West"]
categories = ["Electronics", "Clothing", "Furniture", "Sports"]
products = [
    "Laptop","Phone","Tablet","Chair","Table",
    "Shoes","T-Shirt","Football","Headphones","Monitor"
]

rows = []

for i in range(5000):
    order_date = datetime(2023,1,1) + timedelta(days=random.randint(0,365))
    sales = round(random.uniform(20,500),2)
    quantity = random.randint(1,5)
    profit = round(sales * random.uniform(0.05,0.3),2)

    rows.append([
        i+1,
        order_date,
        random.randint(1000,2000),
        f"Customer_{random.randint(1,1000)}",
        random.choice(regions),
        "State_"+str(random.randint(1,20)),
        random.choice(categories),
        random.choice(products),
        sales,
        quantity,
        profit
    ])

columns = [
"Order_ID","Order_Date","Customer_ID","Customer_Name",
"Region","State","Product_Category","Product_Name",
"Sales","Quantity","Profit"
]

df = pd.DataFrame(rows, columns=columns)
df.to_csv("ecommerce_sales.csv", index=False)
print("Dataset generated successfully.")
