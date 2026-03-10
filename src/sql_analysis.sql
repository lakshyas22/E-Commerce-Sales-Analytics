
-- Top 10 customers by revenue
SELECT Customer_Name, SUM(Sales) AS Total_Revenue
FROM ecommerce_sales
GROUP BY Customer_Name
ORDER BY Total_Revenue DESC
LIMIT 10;

-- Revenue by category
SELECT Product_Category, SUM(Sales) AS Revenue
FROM ecommerce_sales
GROUP BY Product_Category;

-- Monthly sales
SELECT MONTH(Order_Date) AS Month, SUM(Sales) AS Monthly_Revenue
FROM ecommerce_sales
GROUP BY Month;

-- Most profitable products
SELECT Product_Name, SUM(Profit) AS Total_Profit
FROM ecommerce_sales
GROUP BY Product_Name
ORDER BY Total_Profit DESC;

-- Sales by region
SELECT Region, SUM(Sales) AS Total_Sales
FROM ecommerce_sales
GROUP BY Region;
