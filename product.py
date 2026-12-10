
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Import dataset
df = pd.read_csv("product.csv")

# 2. Display dataset
print(df.head())

# 3. Check missing values
print(df.isnull().sum())

# 4. Clean data
df = df.drop_duplicates()

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)

df["Price"] = pd.to_numeric(
    df["Price"], errors="coerce"
)

df = df.dropna(
    subset=["Date", "Product", "City", "Quantity", "Price"]
)

# 5. Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\nTotal Sales:")
print(df["Total_Sales"].sum())

# 6. Monthly sales
df["Month"] = df["Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")[
    "Total_Sales"
].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# 7. Top-selling products
top_products = df.groupby("Product")[
    "Quantity"
].sum().sort_values(ascending=False)

print("\nTop Selling Products:")
print(top_products)

# 8. Sales by city
city_sales = df.groupby("City")[
    "Total_Sales"
].sum().sort_values(ascending=False)

print("\nSales by City:")
print(city_sales)

# 9. Monthly sales chart
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# 10. Top products chart
top_products.plot(kind="bar")
plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.tight_layout()
plt.show()

# 11. City sales chart
city_sales.plot(kind="bar")
plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# 12. Save cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nSales Analysis Completed!")
