import pandas as pd
import numpy as np
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import RAW_DATA_PATH, PROCESSED_DATA_PATH

def load_data():
    """Load raw data from CSV files"""
    print("📂 Loading data from raw files...")
    
    customers_df = pd.read_csv(f'{RAW_DATA_PATH}/customers.csv')
    products_df = pd.read_csv(f'{RAW_DATA_PATH}/products.csv')
    transactions_df = pd.read_csv(f'{RAW_DATA_PATH}/transactions.csv')
    
    print("✅ Data loaded successfully")
    return customers_df, products_df, transactions_df

def clean_data(customers_df, products_df, transactions_df):
    """Clean and validate data"""
    print("🧹 Cleaning data...")
    
    # Remove duplicates
    transactions_df = transactions_df.drop_duplicates()
    customers_df = customers_df.drop_duplicates()
    products_df = products_df.drop_duplicates()
    
    # Remove nulls
    transactions_df = transactions_df.dropna()
    customers_df = customers_df.dropna()
    products_df = products_df.dropna()
    
    # Remove invalid quantities
    transactions_df = transactions_df[transactions_df['quantity'] > 0]
    
    print("✅ Data cleaned successfully")
    return customers_df, products_df, transactions_df

def transform_data(customers_df, products_df, transactions_df):
    """Transform and enrich data"""
    print("🔄 Transforming data...")
    
    # Convert date columns
    transactions_df['transaction_date'] = pd.to_datetime(transactions_df['transaction_date'])
    customers_df['signup_date'] = pd.to_datetime(customers_df['signup_date'])
    
    # Merge transactions with product info
    transactions_df = transactions_df.merge(products_df, on='product_id', how='left')
    
    # Calculate transaction amount
    transactions_df['amount'] = transactions_df['quantity'] * transactions_df['price']
    
    # Merge with customer info
    transactions_df = transactions_df.merge(customers_df[['customer_id', 'region', 'segment']], on='customer_id', how='left')
    
    # Extract date features
    transactions_df['year'] = transactions_df['transaction_date'].dt.year
    transactions_df['month'] = transactions_df['transaction_date'].dt.month
    transactions_df['day'] = transactions_df['transaction_date'].dt.day
    transactions_df['day_of_week'] = transactions_df['transaction_date'].dt.day_name()
    
    print("✅ Data transformed successfully")
    return transactions_df

def main():
    """Main ETL pipeline"""
    # Load data
    customers_df, products_df, transactions_df = load_data()
    
    # Clean data
    customers_df, products_df, transactions_df = clean_data(customers_df, products_df, transactions_df)
    
    # Transform data
    transactions_df = transform_data(customers_df, products_df, transactions_df)
    
    # Create processed data directory if it doesn't exist
    os.makedirs(PROCESSED_DATA_PATH, exist_ok=True)
    
    # Save processed data
    transactions_df.to_csv(f'{PROCESSED_DATA_PATH}/processed_transactions.csv', index=False)
    
    print(f"✅ Processed data saved to {PROCESSED_DATA_PATH}/processed_transactions.csv")

if __name__ == "__main__":
    main()