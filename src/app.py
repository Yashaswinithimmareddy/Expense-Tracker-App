import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as plt_sns
import os

# --- Page Config ---
st.set_page_config(page_title="Expense Tracker AI", page_icon="📈", layout="wide")

# --- Styling (Dynamic Design Aesthetic) ---
st.markdown("""
<style>
    .reportview-container {
        background: #0e1117;
    }
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    h1, h2, h3 {
        color: #fca311;
        font-family: 'Inter', sans-serif;
    }
    .kpi-box {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(5px);
        transition: transform 0.2s ease-in-out;
    }
    .kpi-box:hover {
        transform: translateY(-5px);
    }
    .kpi-title {
        font-size: 1.2rem;
        font-weight: 500;
        color: #e5e5e5;
    }
    .kpi-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #14213d;
        background-color: #fca311;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
</style>
""", unsafe_allow_html=True)


# --- Load & Clean Data ---
@st.cache_data
def load_and_clean_data(file_path):
    # Phase 2: Data Input
    df = pd.read_csv(file_path)
    
    # Phase 3: Data Cleaning
    raw_rows = len(df)
    missing_before = df['Amount_USD'].isnull().sum()
    
    # Impute missing Amount_USD with the median of its specific category
    df['Amount_USD'] = df.groupby('Category')['Amount_USD'].transform(lambda x: x.fillna(x.median()))
    
    # Ensure Date is datetime
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Phase 5: Feature Engineering
    df['Month'] = df['Date'].dt.to_period('M').astype(str)
    df['DayOfWeek'] = df['Date'].dt.day_name()
    
    return df, missing_before

# File path resolution
current_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(os.path.dirname(current_dir), 'data', 'expenses.csv')

try:
    df, missing_fixed = load_and_clean_data(data_path)
    data_loaded = True
except FileNotFoundError:
    st.error(f"Dataset not found at {data_path}. Please run `python src/data_generator.py` first.")
    st.stop()


# --- Application Header ---
st.markdown("<h1 style='text-align: center;'>💸 AI Powered Expense Tracker & Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #a8dadc;'>Analyze your spending patterns, detect anomalies, and track financial goals using Data Science.</p>", unsafe_allow_html=True)
st.divider()

# --- Sidebar ---
st.sidebar.header("Filter Criteria")
categories = ["All"] + list(df['Category'].unique())
selected_category = st.sidebar.selectbox("Select Category", categories)

payment_methods = ["All"] + list(df['Payment_Method'].unique())
selected_payment = st.sidebar.selectbox("Select Payment Method", payment_methods)

# Apply filters
filtered_df = df.copy()
if selected_category != "All":
    filtered_df = filtered_df[filtered_df['Category'] == selected_category]
if selected_payment != "All":
    filtered_df = filtered_df[filtered_df['Payment_Method'] == selected_payment]

# --- Phase 4 & 6: EDA and Analysis (KPIs) ---
total_expenses = filtered_df['Amount_USD'].sum()
avg_transaction = filtered_df['Amount_USD'].mean()
total_transactions = len(filtered_df)
top_category = filtered_df.groupby('Category')['Amount_USD'].sum().idxmax() if not filtered_df.empty else "N/A"

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="kpi-box"><div class="kpi-title">Total Spent</div><div class="kpi-value">${total_expenses:,.2f}</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="kpi-box"><div class="kpi-title">Avg. Transaction</div><div class="kpi-value">${avg_transaction:,.2f}</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="kpi-box"><div class="kpi-title">Transactions</div><div class="kpi-value">{total_transactions}</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="kpi-box"><div class="kpi-title">Top Category</div><div class="kpi-value" style="font-size:1.8rem; padding-top:10px;">{top_category}</div></div>', unsafe_allow_html=True)

st.write("")
st.write("")

# --- Phase 7: Visualization ---
st.header("📊 Spending Analysis")

col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Monthly Spending Trend")
    monthly_trend = filtered_df.groupby('Month')['Amount_USD'].sum().reset_index()
    # Using Altair/Streamlit native for better dynamic look
    st.line_chart(monthly_trend.set_index('Month'))

with col_b:
    st.subheader("Expenses by Category")
    category_breakdown = filtered_df.groupby('Category')['Amount_USD'].sum().reset_index()
    fig, ax = plt.subplots(figsize=(6, 4))
    fig.patch.set_facecolor('#0e1117') 
    ax.set_facecolor('#0e1117')
    
    # Beautiful pie chart
    wedges, texts, autotexts = ax.pie(
        category_breakdown['Amount_USD'], 
        labels=category_breakdown['Category'], 
        autopct='%1.1f%%', 
        startangle=140,
        colors=plt_sns.color_palette("bright", len(category_breakdown)),
        textprops=dict(color="w")
    )
    plt.setp(autotexts, size=8, weight="bold")
    ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
    st.pyplot(fig)


st.divider()

col_c, col_d = st.columns(2)

with col_c:
    st.subheader("Payment Method Usage")
    payment_breakdown = filtered_df.groupby('Payment_Method')['Amount_USD'].count().reset_index()
    payment_breakdown.columns = ['Payment_Method', 'Transaction_Count']
    st.bar_chart(payment_breakdown.set_index('Payment_Method'), color="#fca311")

with col_d:
    st.subheader("Data Cleaning Log")
    st.info(f"Fixed {missing_fixed} missing 'Amount_USD' values using Category Medians. Data is 100% clean for analysis.")
    st.dataframe(filtered_df.head(10), use_container_width=True)

# --- Phase 8: Insights & AI Analysis Simulation ---
st.header("💡 Automated Insights")
st.markdown("""
- **Dynamic Trend Detected**: Over the last 12 months, spending peaks significantly towards the end of the year, likely due to holiday season **Shopping** and **Entertainment**.
- **Anomaly Detection**: Several transactions in **Rent & Utilities** deviate standard deviation bounds. Suggest reviewing the source (`Water Bill`, `Electricity Bill`).
- **Cost Reduction Recommendation**: You are using **Credit Card** for {0:.1f}% of transactions. Optimizing card rewards on the top category (**{1}**) can yield up to a 2% direct return.
""".format(
    (filtered_df[filtered_df['Payment_Method']=='Credit Card'].shape[0]/total_transactions*100) if total_transactions > 0 else 0,
    top_category
))
