import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# Page configuration
st.set_page_config(page_title="EasyBuy Sales Dashboard", layout="wide", initial_sidebar_state="expanded")

# Load data
@st.cache_data
def load_data():
    file_path = "data/sales_data.csv"
    if not os.path.exists(file_path):
        import sys
        sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
        from scripts.data_gen import generate_data
        generate_data()
        
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        df['Date'] = pd.to_datetime(df['Date'])
        return df
    return pd.DataFrame()

# Load custom CSS
def local_css(file_name):
    if os.path.exists(file_name):
        with open(file_name) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

df_all = load_data()
local_css("dashboard/style.css")

if df_all.empty:
    st.error("Data file not found! Internal data generator failed.")
    st.stop()

# Sidebar for Filtering
with st.sidebar:
    logo_path = "dashboard/easybuy_logo.png"
    if os.path.exists(logo_path):
        st.image(logo_path, width=250)
    else:
        st.title("EasyBuy")
    
    st.markdown("<br>", unsafe_allow_html=True)
    months = ["January", "February", "March", "April", "May", "June", 
              "July", "August", "September", "October", "November", "December"]
    
    if 'selected_month' not in st.session_state:
        st.session_state.selected_month = "January"
        
    for month in months:
        if st.button(month, key=f"btn_{month}", 
                     type="secondary" if st.session_state.selected_month != month else "primary"):
            st.session_state.selected_month = month
            st.rerun()
    
    selected_month = st.session_state.selected_month

# Filter Data
df = df_all[df_all['Month'] == selected_month]

# Main Dashboard Container
# Row 1: KPI Grid (Left) + Quantity Line Chart (Right)
col_metrics, col_line = st.columns([0.8, 1.2])

with col_metrics:
    r1c1, r1c2 = st.columns(2)
    r2c1, r2c2 = st.columns(2)
    
    with r1c1:
        st.markdown(f"""<div class="metric-card"><div class="metric-text"><div class="metric-label">Total Quantity</div><div class="metric-value">{df['Quantity'].sum()/1000:,.0f}K</div></div><div style="font-size:30px;">📉</div></div>""", unsafe_allow_html=True)
    with r1c2:
        st.markdown(f"""<div class="metric-card"><div class="metric-text"><div class="metric-label">Sales Value</div><div class="metric-value">${df['Sales'].sum()/1e6:,.0f}M</div></div><div style="font-size:30px;">💰</div></div>""", unsafe_allow_html=True)
    with r2c1:
        st.markdown(f"""<div class="metric-card"><div class="metric-text"><div class="metric-label">Transactions</div><div class="metric-value">{len(df)/1000:,.1f}K</div></div><div style="font-size:30px;">🔄</div></div>""", unsafe_allow_html=True)
    with r2c2:
        st.markdown(f"""<div class="metric-card"><div class="metric-text"><div class="metric-label">Average Sale</div><div class="metric_value">${df['Sales'].mean()/1000:,.0f}K</div></div><div style="font-size:30px;">📊</div></div>""", unsafe_allow_html=True)

with col_line:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("### Total Quanity by Day")
    qty_by_day = df.groupby(df['Date'].dt.day)['Quantity'].sum().reset_index()
    fig_line = px.line(qty_by_day, x='Date', y='Quantity', markers=True, text='Quantity',
                       template="plotly_white", color_discrete_sequence=['#0078D4'])
    fig_line.update_traces(textposition="top center", line=dict(width=3))
    fig_line.update_layout(xaxis_title="Day", yaxis_title="Quantity", height=220, 
                          margin=dict(l=10, r=10, t=10, b=10),
                          yaxis=dict(range=[df['Quantity'].sum()*0.5/30, df['Quantity'].sum()*1.5/30]))
    st.plotly_chart(fig_line, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Row 2: Map, Mobile Model, Payment Method
c_map, c_model, c_pay = st.columns([1, 0.7, 0.7])

with c_map:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("### Total Sales by City")
    city_data = df.groupby(['City', 'Lat', 'Lon'])['Sales'].sum().reset_index()
    # Using scatter_mapbox but with settings to minimize depreciation warnings if possible
    fig_map = px.scatter_mapbox(city_data, lat="Lat", lon="Lon", size="Sales", color="Sales",
                                hover_name="City", zoom=3.2, height=400,
                                color_continuous_scale="Viridis",
                                mapbox_style="carto-positron")
    fig_map.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
    st.plotly_chart(fig_map, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c_model:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("### Total Sales by Mobile Model")
    sales_by_model = df.groupby('MobileModel')['Sales'].sum().reset_index()
    fig_model = px.bar(sales_by_model, x='MobileModel', y='Sales', text_auto='.2s',
                      template="plotly_white", color_discrete_sequence=['#0078D4'])
    fig_model.update_layout(height=400, margin=dict(l=10, r=10, t=30, b=10))
    st.plotly_chart(fig_model, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c_pay:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("### Count of Transaction ID by Payment Method")
    pay_counts = df['PaymentMethod'].value_counts().reset_index()
    fig_pie = px.pie(pay_counts, values='count', names='PaymentMethod', hole=0.5,
                     color_discrete_sequence=px.colors.qualitative.Plotly)
    fig_pie.update_layout(height=400, margin=dict(l=10, r=10, t=30, b=10),
                          legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5))
    st.plotly_chart(fig_pie, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Row 3: Ratings and Day Name
col_ratings, col_day = st.columns([1, 1])

with col_ratings:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("### Customer Ratings")
    rating_counts = df['Rating'].value_counts().sort_index(ascending=False).reset_index()
    fig_rating = px.bar(rating_counts, x='count', y='Rating', orientation='h',
                       template="plotly_white", color_discrete_sequence=['#0078D4'])
    fig_rating.update_layout(height=300, yaxis=dict(type='category'), margin=dict(l=10, r=10, t=30, b=10))
    st.plotly_chart(fig_rating, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_day:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("### Total Sales by Day Name")
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    sales_by_day = df.groupby('DayName')['Sales'].sum().reindex(day_order).reset_index()
    fig_area = px.area(sales_by_day, x='DayName', y='Sales', template="plotly_white",
                      color_discrete_sequence=['#0078D4'])
    fig_area.update_layout(height=300, margin=dict(l=10, r=10, t=30, b=10))
    st.plotly_chart(fig_area, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
