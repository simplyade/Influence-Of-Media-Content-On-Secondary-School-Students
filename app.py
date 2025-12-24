import streamlit as st
import pandas as pd
import plotly.express as px
from scipy.stats import pearsonr
import statsmodels.api as sm

# 1. Page Configuration
st.set_page_config(page_title="CMIDS Dashboard - Deborah Olubukunmi", layout="wide")

# Custom CSS for Nigerian Academic Theme
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; border: 1px solid #e0e0e0; box-shadow: 2px 2px 5px rgba(0,0,0,0.05); }
    h1 { color: #1e3a8a; }
    </style>
    """, unsafe_allow_html=True)

# 2. Sidebar and Cache Management
st.sidebar.header("Research Dashboard")

if st.sidebar.button("Clear Cache & Refresh"):
    st.cache_data.clear()
    st.rerun()

@st.cache_data
def load_data():
    # Make sure this matches your local CSV filename exactly
    file_path = 'data/bukunmi_research_data_200.csv'
    df = pd.read_csv(file_path)
    
    # Ensures we use exactly 200 rows
    df = df.head(200)
    
    # Calculate Practice_Index if missing (Indentation Fixed)
    if 'Practice_Index' not in df.columns:
        df['Practice_Index'] = (df['Practice_Prayer'] + df['Practice_Warfare']) / 2
    
    return df # Fixed indentation

try:
    df = load_data()
    
    # Sidebar Filters
    selected_class = st.sidebar.multiselect("Select Class Level", options=df['Class'].unique(), default=df['Class'].unique())
    filtered_df = df[df['Class'].isin(selected_class)]

    # 3. Main Title
    st.title("Influence of Christian Media on SSS Students")
    st.markdown("**Research Area:** Olorunsogo Local Government Area, Oyo State")
    st.info(f"Analysis for: {', '.join(selected_class)} (Sample Size: {len(filtered_df)})")

    # 4. Key Metrics (Chapter 4 Alignment)
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Respondents (N)", len(filtered_df))
    col2.metric("Avg. Gospel Music Freq", f"{filtered_df['Music_Freq'].mean():.2f} / 5")
    col3.metric("Avg. Movie Freq", f"{filtered_df['Movie_Freq'].mean():.2f} / 5")

    # 5. Tabs for Analysis
    tab1, tab2, tab3, tab4 = st.tabs(["Media Consumption", "Doctrinal Knowledge", "Hypothesis Testing", "Predictive Influence"])

    with tab1:
        st.subheader("RQ1: Frequency of Media Engagement")
        c1, c2 = st.columns(2)
        fig_mu = px.histogram(filtered_df, x="Music_Freq", nbins=5, title="Daily Gospel Music Usage", color_discrete_sequence=['#10b981'], labels={'Music_Freq':'Frequency (1-5)'})
        c1.plotly_chart(fig_mu, use_container_width=True) # Fixed parameter
        
        fig_mo = px.histogram(filtered_df, x="Movie_Freq", nbins=5, title="Christian Movie Usage", color_discrete_sequence=['#3b82f6'], labels={'Movie_Freq':'Frequency (1-5)'})
        c2.plotly_chart(fig_mo, use_container_width=True) # Fixed parameter

    with tab2:
        st.subheader("RQ2: The Knowledge-Practice Gap")
        st.write(f"Aggregate Mean Doctrinal Score: **{filtered_df['Total_Doc_Score'].mean():.2f} / 2.0**")
        fig_box = px.box(filtered_df, x="Class", y="Total_Doc_Score", color="Class", title="Knowledge Distribution by Level")
        st.plotly_chart(fig_box, use_container_width=True)

    with tab3:
        st.subheader("Hypothesis: Media Influence on Practice")
        r, p = pearsonr(filtered_df['Music_Freq'], filtered_df['Practice_Index'])
        
        ca, cb = st.columns([2, 1])
        with ca:
            fig_scat = px.scatter(filtered_df, x="Music_Freq", y="Practice_Index", trendline="ols", title="Correlation: Music vs Practice Index")
            st.plotly_chart(fig_scat, use_container_width=True)
        
        with cb:
            st.metric("Correlation (r)", f"{r:.3f}")
            st.write(f"**P-Value:** {p:.4f}")
            if p < 0.05:
                st.success("Result: SIGNIFICANT. Reject Null Hypothesis.")
            else:
                st.warning("Result: NOT SIGNIFICANT.")

    with tab4:
        st.subheader("Regression Analysis")
        X = sm.add_constant(filtered_df['Movie_Freq'])
        model = sm.OLS(filtered_df['Total_Doc_Score'], X).fit()
        
        cs, cv = st.columns([1, 2])
        with cs:
            st.metric("R-Squared", f"{model.rsquared:.3f}")
            st.write("**Observation:** Movies play a measurable role in shaping doctrinal worldview.")
        
        with cv:
            fig_reg = px.scatter(filtered_df, x="Movie_Freq", y="Total_Doc_Score", trendline="ols", title="Regression: Movie Freq vs Doctrinal Score")
            st.plotly_chart(fig_reg, use_container_width=True)

except FileNotFoundError:
    st.error("Missing Data File! Please ensure 'bukunmi_research_data_200.csv' is in your project folder.")

st.divider()
st.caption("Ayanwale Deborah Olubukunmi | PGDE Research Project © 2025")