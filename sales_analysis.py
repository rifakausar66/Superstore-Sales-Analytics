import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("data/sales.csv")

# Dataset Information
print("First 5 Rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nInfo:")
print(df.info())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate Rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Remove Empty Columns
df = df.drop(columns=["ind1", "ind2"])

print("\nNew Shape:")
print(df.shape)

# Total Sales
print("\nTotal Sales:")
print(df["Sales"].sum())

# Total Profit
print("\nTotal Profit:")
print(df["Profit"].sum())

# Total Quantity
print("\nTotal Quantity Sold:")
print(df["Quantity"].sum())

# Sales by Region
region_sales = df.groupby("Region")["Sales"].sum()

print("\nSales by Region:")
print(region_sales)

# Top 10 Products
top_products = df.groupby("Product Name")["Sales"].sum()

print("\nTop 10 Products:")
print(top_products.sort_values(ascending=False).head(10))

# Convert Date Column
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

# Monthly Sales
monthly_sales = df.groupby(df["Order Date"].dt.month)["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Category Sales
category_sales = df.groupby("Category")["Sales"].sum()

print("\nCategory Sales:")
print(category_sales)

# Profit by Category
profit_category = df.groupby("Category")["Profit"].sum()

print("\nProfit by Category:")
print(profit_category)

# Save Cleaned Dataset
df.to_csv("data/cleaned_sales.csv", index=False)

# ------------------------
# Charts
# ------------------------

# Region Sales Chart
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.savefig("charts/region_sales.png")
plt.show()

# Monthly Sales Chart
monthly_sales.plot(kind="line")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("charts/monthly_sales.png")
plt.show()

# Category Sales Chart
category_sales.plot(kind="bar")
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.savefig("charts/category_sales.png")
plt.show()

# Profit by Category Chart
profit_category.plot(kind="bar")
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.savefig("charts/profit_by_category.png")
plt.show()

print("\nProject Completed Successfully!")