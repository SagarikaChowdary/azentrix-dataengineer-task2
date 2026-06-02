import streamlit as st
import pandas as pd

orders = pd.read_parquet(
    "data/processed/olist_orders_dataset.parquet"
)

payments = pd.read_parquet(
    "data/processed/olist_order_payments_dataset.parquet"
)

st.title("Mini Data Lakehouse Dashboard")

st.metric(
    "Total Orders",
    len(orders)
)

st.metric(
    "Total Payments",
    round(payments["payment_value"].sum(), 2)
)

payment_type = (
    payments.groupby("payment_type")["payment_value"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(payment_type)