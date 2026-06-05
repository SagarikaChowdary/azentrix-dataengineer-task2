import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="Mini Lakehouse Dashboard",
    page_icon="📊",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================
st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #020b2d 0%,
        #04194f 45%,
        #082b72 100%
    );
}

[data-testid="stSidebar"] {
    background-color: #06153d;
    border-right: 2px solid #35c7ff;
}

h1,h2,h3,h4,h5,h6,p,label,span {
    color:white !important;
}

.dashboard-title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#6fe6ff;
    margin-bottom:10px;
}

.dashboard-subtitle{
    text-align:center;
    color:#9cefff;
    font-size:16px;
    margin-bottom:20px;
}

.kpi-card{
    background: linear-gradient(
        135deg,
        rgba(8,25,70,0.95),
        rgba(14,45,120,0.95)
    );

    padding:20px;
    border-radius:18px;
    border:2px solid #35c7ff;

    box-shadow:
        0 0 12px rgba(53,199,255,0.5),
        0 0 25px rgba(53,199,255,0.25);

    text-align:center;
}

.kpi-card:hover{
    transform:translateY(-4px);
    transition:0.3s;
}

.metric-title{
    color:#6fe6ff;
    font-size:18px;
    font-weight:600;
}

.metric-value{
    color:white;
    font-size:32px;
    font-weight:bold;
}

.chart-container{
    background: rgba(8,25,70,0.92);
    border: 2px solid #35c7ff;
    border-radius: 18px;
    padding: 10px;
    margin-bottom: 20px;

    box-shadow:
        0 0 10px rgba(53,199,255,0.5),
        0 0 20px rgba(53,199,255,0.3),
        0 0 40px rgba(53,199,255,0.15);
}

.chart-container:hover{
    transform:translateY(-4px);
    transition:0.3s;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD DATA
# =====================================================
@st.cache_data
def load_data():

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

    return df
df = load_data()
# =====================================================
# CHART STYLING FUNCTION
# =====================================================
def style_chart(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="white",
            size=13
        ),
        title_font=dict(
            size=20,
            color="#6fe6ff"
        ),
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    fig.update_xaxes(
        gridcolor="rgba(53,199,255,0.15)",
        linecolor="#35c7ff"
    )

    fig.update_yaxes(
        gridcolor="rgba(53,199,255,0.15)",
        linecolor="#35c7ff"
    )

    return fig

# =====================================================
# SIDEBAR
# =====================================================
st.sidebar.title("🎛 Dashboard Filters")

status_options = df["order_status"].dropna().unique()

status_filter = st.sidebar.multiselect(
    "Order Status",
    status_options,
    default=status_options
)

payment_options = df["payment_type"].dropna().unique()

payment_filter = st.sidebar.multiselect(
    "Payment Type",
    payment_options,
    default=payment_options
)

filtered_df = df[
    (df["order_status"].isin(status_filter))
    &
    (df["payment_type"].isin(payment_filter))
]

# =====================================================
# HEADER
# =====================================================
st.markdown(
    '<div class="dashboard-title">🚀 Mini Lakehouse Analytics Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">Real-Time E-Commerce Analytics • Orders • Payments • Lakehouse Metrics</div>',
    unsafe_allow_html=True
)

# =====================================================
# KPI CARDS
# =====================================================
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="metric-title">Total Orders</div>
        <div class="metric-value">{filtered_df['order_id'].nunique():,}</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="metric-title">Total Payments</div>
        <div class="metric-value">{len(filtered_df):,}</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="metric-title">Avg Payment</div>
        <div class="metric-value">₹ {filtered_df['payment_value'].mean():,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="metric-title">Payment Types</div>
        <div class="metric-value">{filtered_df['payment_type'].nunique()}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# =====================================================
# ROW 1
# =====================================================
c1, c2 = st.columns(2)

with c1:

    status_df = filtered_df["order_status"].value_counts().reset_index()
    status_df.columns = ["Status", "Count"]

    fig1 = px.bar(
        status_df,
        x="Status",
        y="Count",
        title="Orders By Status",
        color="Count",
        color_continuous_scale="Blues"
    )

    fig1 = style_chart(fig1)

    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c2:

    fig2 = px.pie(
        filtered_df,
        names="payment_type",
        hole=0.6,
        title="Payment Type Distribution",
        color_discrete_sequence=[
            "#35c7ff",
            "#4f7cff",
            "#00e1ff",
            "#6fe6ff"
        ]
    )

    fig2 = style_chart(fig2)

    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# =====================================================
# ROW 2
# =====================================================
c3, c4 = st.columns(2)

with c3:

    fig3 = px.histogram(
        filtered_df,
        x="payment_value",
        nbins=40,
        title="Payment Value Distribution",
        color_discrete_sequence=["#35c7ff"]
    )

    fig3 = style_chart(fig3)

    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c4:

    revenue = (
        filtered_df.groupby("payment_type")
        ["payment_value"]
        .sum()
        .reset_index()
    )

    fig4 = px.bar(
        revenue,
        x="payment_type",
        y="payment_value",
        title="Revenue by Payment Type",
        color="payment_value",
        color_continuous_scale="Blues"
    )

    fig4 = style_chart(fig4)

    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# =====================================================
# ROW 3
# =====================================================
payment_avg = (
    filtered_df.groupby("payment_type")["payment_value"]
    .mean()
    .reset_index()
)

fig5 = px.line(
    payment_avg,
    x="payment_type",
    y="payment_value",
    markers=True,
    title="Average Payment by Type"
)

fig5 = style_chart(fig5)

st.markdown('<div class="chart-container">', unsafe_allow_html=True)
st.plotly_chart(fig5, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# =====================================================
# HEATMAP
# =====================================================
pivot = pd.pivot_table(
    filtered_df,
    index="order_status",
    columns="payment_type",
    values="payment_value",
    aggfunc="count",
    fill_value=0
)

fig6 = px.imshow(
    pivot,
    text_auto=True,
    title="Order Status vs Payment Type Heatmap",
    color_continuous_scale="Blues"
)

fig6 = style_chart(fig6)

st.markdown('<div class="chart-container">', unsafe_allow_html=True)
st.plotly_chart(fig6, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# =====================================================
# RAW DATA
# =====================================================
with st.expander("📄 View Raw Data"):
    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=350
    )
