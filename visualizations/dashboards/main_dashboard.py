import streamlit as st
import pandas as pd
from datetime import datetime
import sys
sys.path.append('.')
from config import PROCESSED_DATA_PATH
from src.visualizer import (
    create_revenue_by_region_chart,
    create_revenue_by_category_chart,
    create_revenue_trend_chart,
    create_orders_by_segment_chart,
    create_average_order_value_chart,
    create_customer_lifetime_value_chart,
    create_heatmap_by_day_and_region
)

# Page configuration
st.set_page_config(
    page_title="E-Commerce Sales Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv(f'{PROCESSED_DATA_PATH}/processed_transactions.csv')
    df['transaction_date'] = pd.to_datetime(df['transaction_date'])
    return df

# Load data
df = load_data()

# Header
st.title("📊 E-Commerce Sales Analytics Dashboard")
st.markdown("---")

# Sidebar filters
st.sidebar.title("🔍 Filters")

# Region filter
selected_regions = st.sidebar.multiselect(
    "Select Region(s)",
    options=df['region'].unique(),
    default=df['region'].unique()
)

# Segment filter
selected_segments = st.sidebar.multiselect(
    "Select Segment(s)",
    options=df['segment'].unique(),
    default=df['segment'].unique()
)

# Category filter
selected_categories = st.sidebar.multiselect(
    "Select Category(ies)",
    options=df['category'].unique(),
    default=df['category'].unique()
)

# Date range filter
date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(df['transaction_date'].min().date(), df['transaction_date'].max().date())
)

# Apply filters
filtered_df = df[
    (df['region'].isin(selected_regions)) &
    (df['segment'].isin(selected_segments)) &
    (df['category'].isin(selected_categories)) &
    (df['transaction_date'].dt.date >= date_range[0]) &
    (df['transaction_date'].dt.date <= date_range[1])
]

# KPI Section
st.subheader("📈 Key Performance Indicators")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    total_revenue = filtered_df['amount'].sum()
    st.metric(
        label="💰 Total Revenue",
        value=f"${total_revenue:,.0f}",
        delta=f"${total_revenue/len(filtered_df):,.0f} per transaction" if len(filtered_df) > 0 else "N/A"
    )

with col2:
    total_transactions = len(filtered_df)
    st.metric(
        label="🛍️ Total Transactions",
        value=f"{total_transactions:,}",
        delta=f"{filtered_df['quantity'].sum():,} units sold"
    )

with col3:
    avg_order_value = filtered_df['amount'].mean()
    st.metric(
        label="💵 Average Order Value",
        value=f"${avg_order_value:,.2f}",
        delta=f"${filtered_df['price'].mean():,.2f} avg product price"
    )

with col4:
    unique_customers = filtered_df['customer_id'].nunique()
    st.metric(
        label="👥 Unique Customers",
        value=f"{unique_customers:,}",
        delta=f"{unique_customers/len(filtered_df)*100 if len(filtered_df) > 0 else 0:.1f}% customers"
    )

with col5:
    unique_products = filtered_df['product_id'].nunique()
    st.metric(
        label="📦 Unique Products",
        value=f"{unique_products:,}",
        delta=f"{len(filtered_df)/unique_products if unique_products > 0 else 0:.1f} avg transactions/product"
    )

st.markdown("---")

# Charts Section
st.subheader("📊 Analytics & Visualizations")

# Row 1: Revenue Trend and Revenue by Region
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        create_revenue_trend_chart(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        create_revenue_by_region_chart(filtered_df),
        use_container_width=True
    )

# Row 2: Revenue by Category and Orders by Segment
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        create_revenue_by_category_chart(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        create_orders_by_segment_chart(filtered_df),
        use_container_width=True
    )

# Row 3: Average Order Value by Category
st.plotly_chart(
    create_average_order_value_chart(filtered_df),
    use_container_width=True
)

# Row 4: Top Customers and Heatmap
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        create_customer_lifetime_value_chart(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        create_heatmap_by_day_and_region(filtered_df),
        use_container_width=True
    )

# Data Table Section
st.markdown("---")
st.subheader("📋 Raw Data")

if st.checkbox("Show detailed transaction data"):
    st.dataframe(
        filtered_df.sort_values('transaction_date', ascending=False),
        use_container_width=True
    )

# Footer
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; padding: 20px;">
        <p><strong>E-Commerce Sales Analytics Dashboard</strong></p>
        <p>Powered by Streamlit, Pandas & Plotly</p>
        <p style="font-size: 0.8em; color: gray;">Last updated: """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """</p>
    </div>
    """,
    unsafe_allow_html=True
)