# End-to-End Sales Analytics

An end-to-end data analytics project focused on analysing sales, purchases, vendor performance, brand profitability, and inventory efficiency using Python, MySQL, and Power BI.

## 1. Project Overview

This project demonstrates an end-to-end data analytics workflow, starting from raw CSV data ingestion into MySQL, followed by SQL-based data aggregation, Python-based data cleaning and exploratory data analysis, and finally interactive business intelligence reporting using Power BI.

The objective is to transform raw sales and purchasing data into meaningful business insights that can support better decisions regarding vendor performance, brand profitability, purchasing patterns, and inventory management.

## 2. Business Objectives

The project focuses on answering the following business questions:

- Which vendors generate the highest sales?
- Which brands contribute the most to overall sales?
- Which vendors contribute the most to total purchasing expenditure?
- How profitable are different vendors and brands?
- Which brands have relatively low sales but high profit margins?
- How does purchasing quantity relate to unit purchase price?
- Which vendors have high estimated unsold inventory value?
- How efficiently are purchased quantities converted into sales?

## 3. Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Statistical Analysis | SciPy |
| Database | MySQL |
| Database Connectivity | SQLAlchemy, PyMySQL |
| Business Intelligence | Microsoft Power BI |
| Data Transformation | Power Query |
| Analytics | SQL, DAX |
| Development Environment | Jupyter Notebook, VS Code |

## 4. Project Workflow

The project follows this workflow:

1. **Data Ingestion:** Load raw CSV files into MySQL database tables using Python.
2. **SQL Aggregation:** Combine purchasing, sales, purchase-price, and freight information using SQL Common Table Expressions (CTEs) and JOIN operations.
3. **Data Cleaning:** Clean and transform the consolidated dataset using Pandas and NumPy.
4. **Feature Engineering:** Calculate gross profit, profit margin, stock turnover, and sales-to-purchase ratio.
5. **Exploratory Data Analysis:** Investigate distributions, outliers, correlations, vendor performance, brand performance, and purchasing patterns.
6. **Statistical Analysis:** Apply confidence interval analysis to compare profit-margin distributions across sales groups.
7. **Power BI Reporting:** Build an interactive dashboard to communicate important business metrics and findings.

## 5. Repository Structure

```text
End-to-End-Sales-Analytics/
│
├── Python/
│   ├── ingestion_db.py
│   ├── get_vendor_summary.py
│   ├── Exploratory Data analysis.ipynb
│   ├── sales_analysis.ipynb
│   └── Vendor Performance Analysis.ipynb
│
├── SQL/
│   ├── 01_create_database.sql
│   ├── 02_table_schema.sql
│   ├── 03_vendor_summary.sql
│   └── 04_analysis_queries.sql
│
├── PowerBI/
│   └── Vendor_Performance_Dashboard.pbix
│
├── Dashboard SVG/
│   └── png/
│
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: The raw dataset and temporary files are excluded from the GitHub repository.*

## 6. Database Design

The project uses a MySQL database named `inventory_db`.

### Source Tables

- `begin_inventory`
- `end_inventory`
- `purchase_prices`
- `purchases`
- `sales`
- `vendor_invoice`

### Processed Table

`vendor_sales_summary`

This table consolidates vendor purchasing information, sales performance, product details, and freight costs.

The table uses a composite primary key consisting of `VENDORNUMBER` and `BRAND`.

## 7. Data Cleaning and Feature Engineering

The consolidated dataset is processed using Python.

The following analytical features are created:

**Gross Profit**

Gross Profit = Total Sales Dollars − Total Purchase Dollars

**Profit Margin**

Profit Margin = (Gross Profit / Total Sales Dollars) × 100

**Stock Turnover (Project Metric)**

Stock Turnover = Total Sales Quantity / Total Purchase Quantity

**Sales-to-Purchase Ratio**

Sales-to-Purchase Ratio = Total Sales Dollars / Total Purchase Dollars

These are project-specific analytical calculations. Gross profit is used as a simplified proxy based on sales and purchase dollars, rather than a fully reconciled accounting cost-of-goods-sold calculation.

## 8. Exploratory Data Analysis

The Python analysis explores:

- Descriptive statistics.
- Numerical distribution analysis.
- Outlier detection using boxplots and the IQR method.
- Correlation analysis.
- Vendor and brand sales performance.
- Purchase contribution and Pareto analysis.
- Bulk purchasing and unit purchase price.
- Estimated unsold inventory value.
- Confidence interval comparisons.

## 9. Power BI Dashboard

The Power BI dashboard presents key business metrics and analytical findings through interactive visualisations.

The dashboard includes:

- Total Sales.
- Total Purchases.
- Gross Profit.
- Profit Margin.
- Unsold Capital.
- Top 10 Vendors by Sales.
- Top 10 Brands by Sales.
- Vendor Purchase Contribution.
- Unsold Capital by Vendor.
- Brand Performance: Sales vs Profit Margin.

**Dashboard Preview**

## 📊 Power BI Dashboard

### Dashboard Overview
![Dashboard Overview](Images/Dashboard%20Overview.png)

### Vendor Analysis
![Vendor Analysis](Images/Vendor%20Analysis.png)

### Inventory Analysis
![Inventory Analysis](Images/Inventory%20Analysis.png)

### Brand Performance
![Brand Performance](Images/Brand%20Performance.png)


## 10. Installation and Setup

### Prerequisites

- Python 3.10 or compatible version.
- MySQL Server.
- MySQL Workbench.
- Microsoft Power BI Desktop.
- Git.

### Step 1: Clone the Repository

```bash
git clone [YOUR_GITHUB_REPOSITORY_URL]
cd End-to-End-Sales-Analytics
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Prepare the Dataset

Obtain the original CSV dataset from:

[ADD DATASET SOURCE AND DOWNLOAD LINK]

Place the CSV files inside the `data/` directory.

The raw dataset is not included in this repository because of its size.

### Step 5: Create the MySQL Database

Execute the SQL scripts in the following order:

1. `01_create_database.sql`
2. `02_table_schema.sql`

### Step 6: Configure Database Credentials

Update the database connection settings in the Python scripts to match your local MySQL installation.

Use your own MySQL username and password. Do not commit passwords or other credentials to GitHub.

### Step 7: Ingest Raw Data

Run:

```bash
python Python/ingestion_db.py
```

### Step 8: Generate Vendor Sales Summary

Run:

```bash
python Python/get_vendor_summary.py
```

This generates the consolidated vendor summary and refreshes the `vendor_sales_summary` table.

### Step 9: Execute SQL Analysis

Use `03_vendor_summary.sql` and `04_analysis_queries.sql` for summary generation and additional business analysis, following the project workflow.

### Step 10: Explore the Power BI Dashboard

Open:

`PowerBI/Vendor_Performance_Dashboard.pbix`

Connect to your local MySQL database if required and refresh the report.

## 11. Key Findings and Business Insights

[ADD VERIFIED FINDINGS FROM YOUR ANALYSIS AND POWER BI DASHBOARD]

Potential areas investigated include:

- Vendor concentration in purchasing expenditure.
- Sales contribution by vendors and brands.
- High-margin brands with relatively low sales.
- Purchasing quantity and unit purchase price patterns.
- Vendors with high estimated unsold inventory value.

## 12. Limitations and Future Improvements

- Validate inventory valuation using actual ending inventory and appropriate unit costs.
- Improve inventory turnover calculations using average inventory.
- Explore incremental data ingestion for larger datasets.
- Add automated data quality checks.
- Improve statistical comparisons using vendor-level aggregated observations.
- Develop more advanced sales forecasting and inventory optimisation models.

## 13. Author

**Sahil Jadhav**

GitHub: 

LinkedIn: 