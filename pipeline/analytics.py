import pandas as pd

orders = pd.read_parquet(
    "data/processed/olist_orders_dataset.parquet"
)

payments = pd.read_parquet(
    "data/processed/olist_order_payments_dataset.parquet"
)

df = orders.merge(
    payments,
    on="order_id",
    how="left"
)

print("\n==============================")
print(" MINI LAKEHOUSE ANALYTICS")
print("==============================\n")

# Query 1
print("1. Top 5 Order Statuses")
print(df["order_status"].value_counts().head())

# Query 2
print("\n2. Payment Type Distribution")
print(df["payment_type"].value_counts())

# Query 3
print("\n3. Average Payment Value")
print(round(df["payment_value"].mean(), 2))

# Query 4
print("\n4. Revenue By Payment Type")
print(
    df.groupby("payment_type")["payment_value"]
      .sum()
      .sort_values(ascending=False)
)

# Query 5
print("\n5. Payment Statistics")
print(df["payment_value"].describe())

print("\nAnalytics Completed Successfully!")