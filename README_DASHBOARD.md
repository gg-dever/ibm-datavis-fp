# Automobile Sales Analysis Dashboard

An interactive Dash/Plotly dashboard for analyzing automobile sales trends during recession and non-recession periods.

## Features

The dashboard includes 8 interactive tabs:

1. **Sales Trends Over Time** - View average automobile sales with optional recession filtering
2. **Advertising & Sales Correlation** - Analyze relationship between advertising spend and sales during non-recession periods
3. **Recession Impact by Vehicle Type** - Compare vehicle type sales during recession vs non-recession periods with filters
4. **GDP During Recession Periods** - Compare GDP trends between recession and non-recession periods
5. **Seasonality Impact** - Bubble chart showing how seasonality affects sales throughout the year
6. **Consumer Confidence & Price Impact** - Analyze relationships between consumer confidence, vehicle price, and sales during recessions
7. **Advertising Expenditure Analysis** - Pie charts showing ad spend distribution by period and vehicle type
8. **Key Metrics** - Summary statistics dashboard with key performance indicators

## Installation

1. Navigate to the project directory:
```bash
cd /Users/gagepiercegaubert/Desktop/ibm-repos/final-proj-dv
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Dashboard

Start the Dash application:
```bash
python dashboard_app.py
```

The dashboard will be available at: `http://localhost:8050`

## Dashboard Features

- **Interactive Charts**: Hover over data points to see detailed information
- **Dynamic Filtering**: Use dropdowns to filter by recession status and vehicle type
- **Responsive Design**: Clean, modern interface with organized tabs
- **Real-time Updates**: All visualizations update instantly based on filter selections
- **Professional Styling**: Consistent color scheme and layout throughout

## Data Source

Data is loaded directly from the IBM Cloud Object Storage URL for automobile sales data.

## Technologies Used

- **Dash**: Web application framework
- **Plotly**: Interactive visualizations
- **Pandas**: Data manipulation and analysis
- **Requests**: HTTP library for data fetching

## Key Insights

The dashboard reveals:
- Significant sales decline during recession periods (typically 20-40% reduction)
- Executive cars and sports cars are most affected by recessions
- Consumer confidence and vehicle price are strong predictors of sales
- Seasonality has modest impact on sales across vehicle types
- Advertising expenditure typically increases during non-recession periods
