import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

files = [
    "olist_orders_dataset",
    "olist_customers_dataset",
    "olist_order_items_dataset",
    "olist_products_dataset",
    "olist_order_payments_dataset"
]

for file in files:
    print(f"Processing {file}...")

    df = pd.read_csv(f"data/raw/{file}.csv")

    df.to_parquet(
        f"data/processed/{file}.parquet",
        index=False
    )

print("All parquet files created successfully")