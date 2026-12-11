
import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("data/sales.csv")

# Step 2: Convert Sales into numeric format
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")

# Step 3: Convert Order Date into datetime
df["order_date"] = pd.to_datetime(
    df["order_date"],
    dayfirst=False,
    errors="coerce"
)

# Step 4: Check data information
print("Dataset Shape:", df.shape)

print("\nData Types:")
print(df.dtypes)

# Step 5: Calculate business KPIs
total_sales = df["sales"].sum()
total_profit = df["profit"].sum()
total_quantity = df["quantity"].sum()
total_orders = df["order_id"].nunique()

print("\n----- RETAIL SALES KPI REPORT -----")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity:", total_quantity)
print("Unique Orders:", total_orders)

# STEP 6: ADVANCED BUSINESS KPIs

# Profit Margin
profit_margin = (total_profit / total_sales) * 100

# Average Order Value
average_order_value = total_sales / total_orders

# Average Quantity Per Order
average_quantity = total_quantity / total_orders

# Total Unique Customers
total_customers = df["customer_name"].nunique()

print("\n----- ADVANCED BUSINESS KPIs -----")

print("Profit Margin:", round(profit_margin, 2), "%")

print("Average Order Value:",
      round(average_order_value, 2))

print("Average Quantity Per Order:",
      round(average_quantity, 2))

print("Total Customers:", total_customers)

# STEP 7: CATEGORY-WISE SALES ANALYSIS

category_sales = df.groupby("category")["sales"].sum()

category_sales = category_sales.sort_values(
    ascending=False
)

print("\n----- CATEGORY-WISE SALES -----")
print(category_sales)
