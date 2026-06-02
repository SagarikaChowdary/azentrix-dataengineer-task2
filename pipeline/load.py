import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://postgres:postgres@localhost:5432/lakehouse"
)

files = [
    "olist_orders_dataset",
    "olist_customers_dataset",
    "olist_order_items_dataset",
    "olist_products_dataset",
    "olist_order_payments_dataset"
]

for file in files:
    df = pd.read_parquet(
        f"data/processed/{file}.parquet"
    )

    df.to_sql(
        file,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"{file} loaded")

print("All tables loaded successfully")