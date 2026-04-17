import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import PROCESSED_DATA_PATH

def load_processed_data():
    """Load processed transaction data"""
    df = pd.read_csv(f'{PROCESSED_DATA_PATH}/processed_transactions.csv')
    df['transaction_date'] = pd.to_datetime(df['transaction_date'])
    return df

def create_revenue_by_region_chart(df):
    """Create bar chart for revenue by region"""
    region_revenue = df.groupby('region')['amount'].sum().sort_values(ascending=False)
    fig = px.bar(
        x=region_revenue.index,
        y=region_revenue.values,
        labels={'x': 'Region', 'y': 'Revenue ($)'},
        title='Revenue by Region',
        color=region_revenue.values,
        color_continuous_scale='Viridis'
    )
    return fig

def create_revenue_by_category_chart(df):
    """Create pie chart for revenue by category"""
    category_revenue = df.groupby('category')['amount'].sum()
    fig = px.pie(
        values=category_revenue.values,
        names=category_revenue.index,
        title='Revenue Distribution by Category'
    )
    return fig

def create_revenue_trend_chart(df):
    """Create line chart for revenue trend over time"""
    daily_revenue = df.groupby(df['transaction_date'].dt.date)['amount'].sum().reset_index()
    daily_revenue.columns = ['date', 'revenue']
    fig = px.line(
        daily_revenue,
        x='date',
        y='revenue',
        labels={'date': 'Date', 'revenue': 'Revenue ($)'},
        title='Daily Revenue Trend',
        markers=True
    )
    fig.update_layout(hovermode='x unified')
    return fig

def create_orders_by_segment_chart(df):
    """Create bar chart for transaction count by segment"""
    segment_orders = df.groupby('segment').size().sort_values(ascending=False)
    fig = px.bar(
        x=segment_orders.index,
        y=segment_orders.values,
        labels={'x': 'Segment', 'y': 'Transaction Count'},
        title='Transaction Count by Customer Segment',
        color=segment_orders.values,
        color_continuous_scale='Blues'
    )
    return fig

def create_average_order_value_chart(df):
    """Create bar chart for average order value by category"""
    aov_by_category = df.groupby('category')['amount'].mean().sort_values(ascending=False)
    fig = px.bar(
        x=aov_by_category.index,
        y=aov_by_category.values,
        labels={'x': 'Category', 'y': 'Average Order Value ($)'},
        title='Average Order Value by Category',
        color=aov_by_category.values,
        color_continuous_scale='Reds'
    )
    return fig

def create_customer_lifetime_value_chart(df):
    """Create bar chart for top 10 customers by lifetime value"""
    customer_ltv = df.groupby('customer_id')['amount'].sum().nlargest(10).sort_values()
    fig = px.barh(
        x=customer_ltv.values,
        y=customer_ltv.index,
        labels={'x': 'Lifetime Value ($)', 'y': 'Customer ID'},
        title='Top 10 Customers by Lifetime Value',
        color=customer_ltv.values,
        color_continuous_scale='Greens'
    )
    return fig

def create_heatmap_by_day_and_region(df):
    """Create heatmap of transactions by day of week and region"""
    heatmap_data = df.groupby(['day_of_week', 'region']).size().unstack(fill_value=0)
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    heatmap_data = heatmap_data.reindex([day for day in day_order if day in heatmap_data.index])
    
    fig = go.Figure(data=go.Heatmap(
        z=heatmap_data.values,
        x=heatmap_data.columns,
        y=heatmap_data.index,
        colorscale='YlOrRd'
    ))
    fig.update_layout(
        title='Transaction Heatmap: Day of Week vs Region',
        xaxis_title='Region',
        yaxis_title='Day of Week'
    )
    return fig

def main():
    """Generate sample visualizations"""
    print("📊 Generating visualizations...")
    df = load_processed_data()
    
    # Create charts
    charts = {
        'revenue_by_region': create_revenue_by_region_chart(df),
        'revenue_by_category': create_revenue_by_category_chart(df),
        'revenue_trend': create_revenue_trend_chart(df),
        'orders_by_segment': create_orders_by_segment_chart(df),
        'aov_by_category': create_average_order_value_chart(df),
        'top_customers': create_customer_lifetime_value_chart(df),
        'heatmap': create_heatmap_by_day_and_region(df)
    }
    
    print("✅ Visualizations generated successfully")
    return charts

if __name__ == "__main__":
    main()