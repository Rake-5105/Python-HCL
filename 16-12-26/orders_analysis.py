import pandas as pd
from pathlib import Path

CSV_FILE = Path(__file__).with_name("orders.csv")
df = pd.read_csv(CSV_FILE, parse_dates=["order_date"])

# 1. Data quality
print(df.shape)
print(df.dtypes)
print("Nulls:", df.isna().sum().sum())
print("Duplicate IDs:", df["order_id"].duplicated().sum())

# 2. Order status
print(df["order_status"].value_counts())

# Revenue excludes cancelled and returned orders
sales = df[~df["order_status"].isin(["Cancelled", "Returned"])]

# 3. Key numbers
print("Revenue:", round(sales["amount"].sum(), 2))
print("Orders:", len(sales))
print("Average order value:", round(sales["amount"].mean(), 2))

# 4. Breakdowns
for col in ["category", "product", "city", "payment_method"]:
    print(f"\nRevenue by {col}")
    print(sales.groupby(col)["amount"].sum().sort_values(ascending=False).round(2))

# 5. Monthly trend
print("\nMonthly revenue")
print(sales.groupby(sales["order_date"].dt.to_period("M"))["amount"].sum().round(2))

# 6. Top 10 customers
print("\nTop customers")
print(sales.groupby(["customer_id", "customer_name"])["amount"].sum().nlargest(10).round(2))