import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import RAW_DATA_PATH, RANDOM_SEED

# Set random seed for reproducibility
np.random.seed(RANDOM_SEED)

def generate_customers(n_customers=5000):
    """Generate synthetic customer data"""
    customer_ids = np.arange(1, n_customers + 1)
    regions = np.random.choice(['North', 'South', 'East', 'West'], n_customers)
    segments = np.random.choice(['Premium', 'Standard', 'Economy'], n_customers)
    
    customers_df = pd.DataFrame({
        'customer_id': customer_ids,
        'region': regions,
        'segment': segments,
        'signup_date': [datetime.now() - timedelta(days=np.random.randint(1, 730)) for _ in range(n_customers)]
    })
    
    return customers_df

def generate_products(n_products=150):
    """Generate synthetic product data"""
    product_ids = np.arange(1, n_products + 1)
    categories = np.random.choice(['Electronics', 'Clothing', 'Home', 'Sports', 'Books'], n_products)
    prices = np.random.uniform(10, 500, n_products)
    
    products_df = pd.DataFrame({
        'product_id': product_ids,
        'category': categories,
        'price': prices
    })
    
    return products_df

def generate_transactions(customers_df, products_df, n_transactions=50000):
    """Generate synthetic transaction data"""
    transaction_ids = np.arange(1, n_transactions + 1)
    customer_ids = np.random.choice(customers_df['customer_id'], n_transactions)
    product_ids = np.random.choice(products_df['product_id'], n_transactions)
    quantities = np.random.randint(1, 5, n_transactions)
    
    # Generate dates over the last 2 years
    start_date = datetime.now() - timedelta(days=730)
    dates = [start_date + timedelta(days=np.random.randint(0, 730)) for _ in range(n_transactions)]
    
    transactions_df = pd.DataFrame({
        'transaction_id': transaction_ids,
        'customer_id': customer_ids,
        'product_id': product_ids,
        'quantity': quantities,
        'transaction_date': dates
    })
    
    return transactions_df

def main():
    """Generate all data files"""
    print("🔄 Generating synthetic data...")
    
    # Create raw data directory if it doesn't exist
    os.makedirs(RAW_DATA_PATH, exist_ok=True)
    
    # Generate data
    customers_df = generate_customers(5000)
    products_df = generate_products(150)
    transactions_df = generate_transactions(customers_df, products_df, 50000)
    
    # Save to CSV
    customers_df.to_csv(f'{RAW_DATA_PATH}/customers.csv', index=False)
    products_df.to_csv(f'{RAW_DATA_PATH}/products.csv', index=False)
    transactions_df.to_csv(f'{RAW_DATA_PATH}/transactions.csv', index=False)
    
    print("✅ Generated 5000 customers")
    print("✅ Generated 150 products")
    print("✅ Generated 50000 transactions")
    print(f"✅ Data saved to {RAW_DATA_PATH}")

if __name__ == "__main__":
    main()