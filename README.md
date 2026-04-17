# E-Commerce Sales Analytics Dashboard

A comprehensive analytics dashboard for e-commerce businesses built with Python, Pandas, Streamlit, and Plotly. This project provides real-time sales analysis, customer insights, and interactive visualizations.

![Streamlit](https://img.shields.io/badge/Streamlit-1.28.1-red)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.0.3-green)
![Plotly](https://img.shields.io/badge/Plotly-5.17.0-purple)

## 🎯 Features

- **Real-time Dashboard**: Interactive Streamlit-based analytics dashboard
- **KPI Tracking**: Key performance indicators at a glance
- **Advanced Filtering**: Filter by region, customer segment, product category, and date range
- **Interactive Charts**: 7+ Plotly visualizations including:
  - Revenue trends over time
  - Regional revenue breakdown
  - Category distribution analysis
  - Customer segment insights
  - Top customer identification
  - Day-of-week heatmaps
- **ETL Pipeline**: Automated data generation, cleaning, and transformation
- **Data Analysis**: Comprehensive sales analysis module
- **Exportable Data**: Download or view raw transaction data

## 📊 Project Structure

```
ecommerce-sales-analytics/
├── data/
│   ├── raw/                          # Raw CSV data files
│   └── processed/                    # Processed data
├── src/
│   ├── data_generator.py            # Synthetic data generation
│   ├── data_processor.py            # ETL pipeline
│   ├── analyzer.py                  # Sales analysis module
│   └── visualizer.py                # Chart creation
├── visualizations/
│   └── dashboards/
│       └── main_dashboard.py        # Streamlit dashboard
├── docs/
│   ├── data_dictionary.md           # Data field definitions
│   └── insights.md                  # Analysis guide
├── config.py                         # Configuration settings
├── requirements.txt                  # Python dependencies
├── .gitignore                        # Git ignore rules
└── README.md                         # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/danyalrahujo/ecommerce-sales-analytics.git
   cd ecommerce-sales-analytics
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Data Setup

4. **Generate synthetic data**
   ```bash
   python src/data_generator.py
   ```
   Expected output: 5,000 customers, 150 products, 50,000 transactions

5. **Process data**
   ```bash
   python src/data_processor.py
   ```
   This cleans, transforms, and enriches the raw data

6. **Run analysis** (optional)
   ```bash
   python src/analyzer.py
   ```
   This generates analysis reports in the terminal

### Launch Dashboard

7. **Start Streamlit app**
   ```bash
   streamlit run visualizations/dashboards/main_dashboard.py
   ```

8. **Access dashboard**
   - Open browser: `http://localhost:8501`
   - Dashboard loads automatically
   - Use sidebar filters for custom analysis

9. **Stop dashboard**
   - Press `Ctrl+C` in terminal

## 📈 Dashboard Features

### KPI Cards
- **Total Revenue**: Sum of all transactions
- **Total Transactions**: Count of orders
- **Average Order Value**: Mean transaction amount
- **Unique Customers**: Total distinct customers
- **Unique Products**: Total products sold

### Interactive Filters
- 📍 Region Filter (North, South, East, West)
- 👥 Segment Filter (Premium, Standard, Economy)
- 🏷️ Category Filter (Electronics, Clothing, Home, Sports, Books)
- 📅 Date Range Picker

### Visualizations
1. **Daily Revenue Trend** - Line chart of revenue over time
2. **Revenue by Region** - Bar chart regional performance
3. **Revenue by Category** - Pie chart category distribution
4. **Orders by Segment** - Bar chart customer segment activity
5. **AOV by Category** - Average order value analysis
6. **Top 10 Customers** - Horizontal bar chart of VIP customers
7. **Transaction Heatmap** - Day of week vs region patterns

### Data Export
- View raw transaction data in table format
- Download capability for further analysis

## 🔧 Configuration

Edit `config.py` to customize:

```python
RAW_DATA_PATH = 'data/raw'           # Raw data location
PROCESSED_DATA_PATH = 'data/processed'  # Processed data location
RANDOM_SEED = 42                     # Reproducibility seed
```

## 📚 Documentation

- **[Data Dictionary](docs/data_dictionary.md)** - Detailed field descriptions
- **[Insights Guide](docs/insights.md)** - How to interpret dashboards and KPIs

## 📊 Data Model

### Raw Data Files
- **customers.csv** - Customer demographics and segments
- **products.csv** - Product catalog with pricing
- **transactions.csv** - Individual transaction records

### Processed Data
- **processed_transactions.csv** - Enriched transactions with merged customer and product data

See [Data Dictionary](docs/data_dictionary.md) for complete field descriptions.

## 🔍 Analysis Capabilities

The project includes built-in analysis for:

- **Regional Analysis**: Revenue, transactions, and customer count by region
- **Category Analysis**: Performance metrics across product categories
- **Segment Analysis**: Customer segment profitability and engagement
- **Time Series Analysis**: Daily revenue trends and patterns
- **Customer Analysis**: Lifetime value and transaction frequency
- **Cohort Analysis**: Custom filtering and drill-down capabilities

## 🛠️ Technology Stack

| Technology | Purpose |
|-----------|---------|
| Python 3.9+ | Core language |
| Pandas 2.0+ | Data manipulation |
| Streamlit 1.28+ | Web dashboard |
| Plotly 5.17+ | Interactive charts |
| NumPy 1.24+ | Numerical computing |
| Scikit-learn 1.3+ | Data analysis |

## 📋 Requirements

See `requirements.txt` for complete dependencies:
- pandas
- numpy
- streamlit
- plotly
- scikit-learn
- python-dotenv

## 🐛 Troubleshooting

### Dashboard won't start
```bash
# Clear Streamlit cache
rm -rf ~/.streamlit/cache

# Reinstall Streamlit
pip install --upgrade streamlit
```

### Data files not found
```bash
# Regenerate data
python src/data_generator.py
python src/data_processor.py
```

### Port 8501 already in use
```bash
# Use different port
streamlit run visualizations/dashboards/main_dashboard.py --server.port 8502
```

### Import errors
```bash
# Verify virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall all dependencies
pip install -r requirements.txt
```

## 🚀 Advanced Usage

### Custom Data Source
Replace the data generation with your own CSV files:
1. Add CSV files to `data/raw/`
2. Modify `src/data_processor.py` to load your data
3. Update column names in analyzer and visualizer

### Scheduled Updates
Use cron (Linux/Mac) or Task Scheduler (Windows) to:
```bash
# Run data pipeline daily
0 2 * * * cd /path/to/project && source venv/bin/activate && python src/data_processor.py
```

### Deploy to Cloud
- **Streamlit Cloud**: Push to GitHub, deploy via streamlit.io
- **Heroku**: Add Procfile and deploy
- **AWS/GCP**: Use container deployment

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

**Danyalrahujo**
- GitHub: [@danyalrahujo](https://github.com/danyalrahujo)
- Project: [ecommerce-sales-analytics](https://github.com/danyalrahujo/ecommerce-sales-analytics)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Last Updated**: 2026-04-17
**Version**: 1.0.0
