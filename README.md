# Motorola Sales Dashboard

This is a dynamic, interactive dashboard built with Streamlit and Plotly to visualize Motorola sales data across India.

## Features
- **Dynamic Filtering**: Filter data by month using the sidebar.
- **Interactive Map**: View sales volume across major Indian cities with bubble size representing sales value.
- **Real-time Metrics**: KPI cards update instantly based on selected filters.
- **Product & Payment Insights**: Visual breakdowns of sales by mobile model and payment method.

## How to Run

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Data** (Optional - already includes `sales_data.csv`):
   ```bash
   python scripts/data_gen.py
   ```

3. **Start Dashboard**:
   ```bash
   streamlit run dashboard/app.py
   ```
