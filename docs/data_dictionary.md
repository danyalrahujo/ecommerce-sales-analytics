# Data Dictionary

## Overview
This document describes all data fields in the E-Commerce Sales Analytics project.

---

## Raw Data Files

### customers.csv
Customer demographic and segmentation information.

| Field | Type | Description |
|-------|------|-------------|
| customer_id | Integer | Unique identifier for each customer |
| region | String | Geographic region (North, South, East, West) |
| segment | String | Customer segment (Premium, Standard, Economy) |
| signup_date | DateTime | Date customer signed up |

---

### products.csv
Product catalog information.

| Field | Type | Description |
|-------|------|-------------|
| product_id | Integer | Unique identifier for each product |
| category | String | Product category (Electronics, Clothing, Home, Sports, Books) |
| price | Float | Product price in USD |

---

### transactions.csv
Individual transaction records.

| Field | Type | Description |
|-------|------|-------------|
| transaction_id | Integer | Unique identifier for each transaction |
| customer_id | Integer | Customer who made the purchase (FK: customers) |
| product_id | Integer | Product purchased (FK: products) |
| quantity | Integer | Number of units purchased |
| transaction_date | DateTime | Date and time of transaction |

---

## Processed Data

### processed_transactions.csv
Enriched transaction data with merged customer and product information.

| Field | Type | Description |
|-------|------|-------------|
| transaction_id | Integer | Unique identifier for each transaction |
| customer_id | Integer | Customer ID |
| product_id | Integer | Product ID |
| quantity | Integer | Units purchased |
| transaction_date | DateTime | Date and time of transaction |
| category | String | Product category |
| price | Float | Product unit price |
| region | String | Customer region |
| segment | String | Customer segment |
| amount | Float | Transaction total (quantity × price) |
| year | Integer | Year of transaction |
| month | Integer | Month of transaction (1-12) |
| day | Integer | Day of month (1-31) |
| day_of_week | String | Day of week name |

---

## Key Metrics Calculated

### KPIs
- **Total Revenue**: Sum of all transaction amounts
- **Total Transactions**: Count of all transactions
- **Average Order Value (AOV)**: Mean transaction amount
- **Total Customers**: Unique customer count
- **Total Products**: Unique product count
- **Average Items per Transaction**: Mean quantity per transaction

### Aggregations

#### By Region
- Total Revenue per region
- Average Order Value per region
- Transaction count
- Unique customers

#### By Category
- Total Revenue per category
- Average Order Value per category
- Transaction count
- Total units sold

#### By Segment
- Total Revenue per segment
- Average Order Value per segment
- Transaction count
- Unique customers

#### By Customer
- **Lifetime Value (LTV)**: Total amount spent by customer
- **Transaction Count**: Number of purchases
- **Segment**: Customer classification
- **Region**: Geographic location

---

## Data Quality Notes

- Transactions with negative quantities are removed during cleaning
- Duplicate records are removed during processing
- Null values are removed during validation
- All dates are normalized to datetime format
- All monetary values are in USD
- Prices range from $10 to $500
- Quantities range from 1 to 4 units per transaction

---

## Data Volume

- **Customers**: 5,000 records
- **Products**: 150 records
- **Transactions**: 50,000 records
- **Date Range**: Last 2 years
- **Total Revenue (Synthetic)**: Varies based on generation