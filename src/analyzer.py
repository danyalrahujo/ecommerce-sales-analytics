import pandas as pd
import numpy as np
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import PROCESSED_DATA_PATH

def load_processed_data():
    """Load processed transaction data"""
    df = pd.read_csv(f'{PROCESSED_DATA_PATH}/processed_transactions.csv')
    df['transaction_date'] = pd.to_datetime(df['transaction_date'])
    return df

def calculate_kpis(df):
    """Calculate key performance indicators"""
    kpis = {
        'total_revenue': df['amount'].sum(),
        'total_transactions': len(df),
        'average_order_value': df['amount'].mean(),
        'total_customers': df['customer_id'].nunique(),
        'total_products': df['product_id'].nunique(),
        'average_items_per_transaction': df['quantity'].mean()
    }
    return kpis

def analyze_by_region(df):
    """Analyze sales by region"""
    region_analysis = df.groupby('region').agg({
        'amount': ['sum', 'mean', 'count'],
        'customer_id': 'nunique'
    }).round(2)
    region_analysis.columns = ['Total Revenue', 'Avg Order Value', 'Transaction Count', 'Unique Customers']
    return region_analysis

def analyze_by_category(df):
    """Analyze sales by product category"""
    category_analysis = df.groupby('category').agg({
        'amount': ['sum', 'mean', 'count'],
        'quantity': 'sum'
    }).round(2)
    category_analysis.columns = ['Total Revenue', 'Avg Order Value', 'Transaction Count', 'Total Units Sold']
    return category_analysis

def analyze_by_segment(df):
    """Analyze sales by customer segment"""
    segment_analysis = df.groupby('segment').agg({
        'amount': ['sum', 'mean', 'count'],
        'customer_id': 'nunique'
    }).round(2)
    segment_analysis.columns = ['Total Revenue', 'Avg Order Value', 'Transaction Count', 'Unique Customers']
    return segment_analysis

def analyze_time_series(df):
    """Analyze revenue trends over time"""
    df_sorted = df.sort_values('transaction_date')
    daily_revenue = df_sorted.groupby(df_sorted['transaction_date'].dt.date)['amount'].sum().reset_index()
    daily_revenue.columns = ['date', 'revenue']
    return daily_revenue

def analyze_customer_value(df):
    """Analyze customer lifetime value"""
    customer_value = df.groupby('customer_id').agg({
        'amount': 'sum',
        'transaction_id': 'count',
        'segment': 'first',
        'region': 'first'
    }).reset_index()
    customer_value.columns = ['customer_id', 'lifetime_value', 'transaction_count', 'segment', 'region']
    customer_value = customer_value.sort_values('lifetime_value', ascending=False)
    return customer_value

def main():
    """Run all analyses"""
    print("📊 Starting analysis...")
    
    # Load data
    df = load_processed_data()
    print("✅ Data loaded")
    
    # Calculate KPIs
    kpis = calculate_kpis(df)
    print("\n📈 KPIs:")
    for key, value in kpis.items():
        print(f"  {key}: {value:,.2f}" if isinstance(value, float) else f"  {key}: {value:,}")
    
    # Regional analysis
    print("\n🌍 Regional Analysis:")
    print(analyze_by_region(df))
    
    # Category analysis
    print("\n🏷️ Category Analysis:")
    print(analyze_by_category(df))
    
    # Segment analysis
    print("\n👥 Segment Analysis:")
    print(analyze_by_segment(df))
    
    # Time series analysis
    print("\n📅 Daily Revenue (first 10 days):")
    print(analyze_time_series(df).head(10))
    
    # Customer value analysis
    print("\n💰 Top 10 Customers by Lifetime Value:")
    print(analyze_customer_value(df).head(10))
    
    print("\n✅ Analysis completed")

if __name__ == "__main__":
    main()