import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="Data Insight Studio — Final Dashboard", layout="wide", page_icon="📊")

# -----------------------------
# App Header
# -----------------------------
st.markdown("""
    <style>
    .main-title {
        text-align: center;
        font-size: 2rem;
        font-weight: 700;
        color: #0d47a1;
        margin-top: 10px;
    }
    .subtitle {
        text-align: center;
        color: #1976d2;
        font-size: 1.1rem;
        margin-bottom: 20px;
    }
    .metric-container {display:flex;justify-content:space-around;flex-wrap:wrap;margin-top:20px;}
    .metric-card {
        background: linear-gradient(135deg, #e3f2fd, #bbdefb);
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.1);
        width: 250px;
        margin: 10px;
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .metric-card:hover {transform: translateY(-5px); box-shadow: 0 6px 20px rgba(0,0,0,0.15);}
    .metric-card h3 {font-size: 1.1rem; color: #1565c0; margin-bottom: 8px;}
    .metric-card p {font-size: 1.4rem; font-weight: bold; color: #0d47a1;}
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>📊 Data Insight Studio</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>An Interactive Analytics Dashboard (Week 6 — Final)</div>", unsafe_allow_html=True)

# -----------------------------
# Sidebar for navigation
# -----------------------------
st.sidebar.title("🔍 Navigation")
page = st.sidebar.radio("Go to", ["Overview", "Visuals", "Insights"])

# -----------------------------
# Upload dataset
# -----------------------------
uploaded_file = st.sidebar.file_uploader("📁 Upload CSV File", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.session_state["data"] = df
    st.sidebar.success("✅ File loaded successfully!")
else:
    st.sidebar.warning("⚠️ Please upload a CSV file to start.")

# -----------------------------
# Function: KPI Cards
# -----------------------------
def kpi_cards(df):
    num = df.select_dtypes(include=np.number)
    total_records = len(df)
    missing_values = df.isnull().sum().sum()
    avg_first = num[num.columns[0]].mean() if not num.empty else 'N/A'
    avg_display = f"{avg_first:.2f}" if isinstance(avg_first, (int, float)) else avg_first

    st.markdown("<div class='metric-container'>", unsafe_allow_html=True)
    st.markdown(f"<div class='metric-card'><h3>📁 Total Records</h3><p>{total_records}</p></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='metric-card'><h3>📉 Missing Values</h3><p>{missing_values}</p></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='metric-card'><h3>🔢 Avg of {num.columns[0] if not num.empty else '—'}</h3><p>{avg_display}</p></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# PAGE 1: Overview
# -----------------------------
if page == "Overview":
    st.header("📊 Overview")
    if "data" in st.session_state:
        df = st.session_state["data"]
        kpi_cards(df)
        st.markdown("### 🧾 Data Preview")
        st.dataframe(df.head())
    else:
        st.warning("Please upload a dataset to view the overview.")

# -----------------------------
# PAGE 2: Visuals
# -----------------------------
elif page == "Visuals":
    st.header("📈 Visualizations")
    if "data" in st.session_state:
        df = st.session_state["data"]
        num_cols = df.select_dtypes(include='number').columns.tolist()

        if len(num_cols) >= 2:
            col1, col2 = st.columns(2)
            with col1:
                x_col = st.selectbox("Select X-axis", num_cols)
            with col2:
                y_col = st.selectbox("Select Y-axis", num_cols, index=1)

            fig = px.scatter(df, x=x_col, y=y_col, title=f"{x_col} vs {y_col}", color=df.columns[0])
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("### 📊 Histogram")
            col = st.selectbox("Select column for distribution", num_cols)
            fig2 = px.histogram(df, x=col, nbins=20, title=f"Distribution of {col}")
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("Not enough numeric columns for visualization.")
    else:
        st.warning("Please upload a dataset to view visuals.")

# -----------------------------
# PAGE 3: Insights
# -----------------------------
elif page == "Insights":
    st.header("🧠 Smart Insights")
    if "data" in st.session_state:
        df = st.session_state["data"]
        desc = df.describe().T
        st.dataframe(desc)

        st.markdown("### 💬 Summary Insights")
        high_var = desc['std'].sort_values(ascending=False).head(3)
        st.write("**Top 3 columns with highest variation:**")
        st.write(high_var)

        st.markdown("""
        #### 🔎 Observations:
        - Columns with higher variation may have greater impact on performance metrics.
        - Analyze outliers using scatter or box plots in the 'Visuals' section.
        """)
    else:
        st.warning("Please upload a dataset to view insights.")
