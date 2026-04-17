"""
Configuration settings for the E-Commerce Analytics project
"""

# Data generation parameters
DATA_GENERATION = {
    'num_customers': 5000,
    'num_products': 150,
    'num_transactions': 50000,
    'start_date': '2023-01-01',
    'end_date': '2025-01-31',
    'regions': ['North', 'South', 'East', 'West', 'Central'],
}

# Product categories
PRODUCT_CATEGORIES = [
    'Electronics',
    'Fashion',
    'Home & Kitchen',
    'Sports & Outdoors',
    'Books & Media',
    'Health & Beauty',
    'Toys & Games',
    'Automotive'
]

# RFM Segmentation thresholds
RFM_SEGMENTS = {
    'Champions': {'recency': 1, 'frequency': 1, 'monetary': 1},
    'Loyal': {'recency': 2, 'frequency': 1, 'monetary': 1},
    'At Risk': {'recency': 3, 'frequency': 2, 'monetary': 2},
    'Lost': {'recency': 4, 'frequency': 3, 'monetary': 3},
}

# File paths
PATHS = {
    'raw_data': 'data/raw/transactions.csv',
    'processed_data': 'data/processed/processed_transactions.csv',
    'customer_data': 'data/processed/customers.csv',
    'product_data': 'data/processed/products.csv',
    'insights': 'docs/insights.md',
}

# Data paths for ETL pipeline
RAW_DATA_PATH = 'data/raw'
PROCESSED_DATA_PATH = 'data/processed'

# Random seed for reproducibility
RANDOM_SEED = 42
