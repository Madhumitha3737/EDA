# 🛒 Walmart Sales - Exploratory Data Analysis (EDA)

## 📌 Project Overview
This project performs Exploratory Data Analysis on Walmart's weekly sales data
to uncover patterns, trends, and key factors influencing sales performance
across 45 stores over multiple years.

## 📂 Dataset
- **Source:** Walmart Store Sales Dataset
- **File:** `walmart.csv`
- **Features:** Store, Date, Weekly_Sales, Holiday_Flag,
  Temperature, Fuel_Price, CPI, Unemployment

## 🔧 Libraries Used
- `pandas` — data loading and manipulation
- `matplotlib` — visualizations
- `seaborn` — statistical plots and heatmaps

## 📊 Analysis Performed

### 1. Statistical Summary
- Shape, data types, missing values check
- Descriptive statistics (mean, median, std, min, max)

### 2. Sales Analysis
- Total sales by store (bar chart)
- Monthly sales trend (line chart)
- Yearly sales comparison (bar chart)

### 3. Holiday Impact
- Average sales on holiday vs non-holiday weeks

### 4. Key Factor Analysis
- Temperature vs Weekly Sales
- Fuel Price vs Weekly Sales
- Unemployment vs Weekly Sales

### 5. Correlation Heatmap
- Identifies relationships between all numeric features
- Reveals which factors most influence weekly sales

## 📈 Key Insights
- A few stores significantly outperform others in total sales
- Sales peak during certain months (holiday season)
- Holiday weeks show higher average sales than non-holiday weeks
- Unemployment has a slight negative correlation with weekly sales
- Temperature and Fuel Price show weak correlation with sales

## 🖼️ Output Charts
| File | Description |
|---|---|
| `sales_by_store.png` | Total sales per store |
| `monthly_sales.png` | Monthly sales trend |
| `yearly_sales.png` | Year-wise sales |
| `holiday_sales.png` | Holiday vs non-holiday |
| `scatter_plots.png` | Factor vs sales scatter plots |
| `correlation_heatmap.png` | Correlation between all features |

## ▶️ How to Run
```bash
pip install pandas matplotlib seaborn
python eda.py
```
