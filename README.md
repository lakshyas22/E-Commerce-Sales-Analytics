# Ecommerce Sales Analytics Dashboard

## Project Overview

This project analyzes ecommerce sales data to uncover key business
insights such as revenue trends, product category performance, and
regional profitability. The data was cleaned and analyzed using Python,
and an interactive dashboard was built using Microsoft Power BI.

The dashboard allows users to explore sales performance through
interactive visualizations and filters.

------------------------------------------------------------------------

## Tools & Technologies

-   Python
-   Pandas
-   Matplotlib
-   Seaborn
-   Power BI

------------------------------------------------------------------------

## Project Workflow

### 1. Data Cleaning

The dataset was cleaned using Python to prepare it for analysis.

Tasks performed: - Removed duplicate records - Handled missing values -
Converted date columns into datetime format - Exported cleaned dataset

Script used: src/data_cleaning.py

------------------------------------------------------------------------

### 2. Exploratory Data Analysis (EDA)

EDA was performed to understand sales patterns and trends.

Visualizations created: - Monthly Sales Trend - Revenue by Product
Category - Profit by Region

Script used: src/eda_analysis.py

Output visualizations stored in: results/

------------------------------------------------------------------------

## Power BI Dashboard

Key Metrics: - Total Revenue - Total Orders - Total Profit

Visualizations: - Sales Trend by Month - Revenue by Product Category -
Profit by Region

Interactive Filter: - Product Category

Example filter values: - Clothing - Electronics - Furniture - Sports

------------------------------------------------------------------------

## Dashboard Preview

(Add your dashboard screenshot here)

------------------------------------------------------------------------

## Project Structure

ecommerce-sales-analytics │ ├── data │ ├── ecommerce_sales.csv │ └──
cleaned_sales.csv │ ├── src │ ├── data_cleaning.py │ └── eda_analysis.py
│ ├── results │ ├── sales_trend.png │ ├── revenue_by_category.png │ ├──
profit_by_region.png │ └── dashboard.png │ └── ecommerce_dashboard.pbix

------------------------------------------------------------------------

## Key Insights

-   Electronics and Furniture contribute significantly to overall
    revenue.
-   Profit varies across regions.
-   Sales fluctuate across different months.

------------------------------------------------------------------------

## Future Improvements

-   Add more filters such as Region and Time Period
-   Perform advanced analysis like customer segmentation
-   Integrate real-time data sources

------------------------------------------------------------------------

## Author

Lakshya Soni
