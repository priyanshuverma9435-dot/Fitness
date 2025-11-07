import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Streamlit page setup
st.set_page_config(page_title="Fitness Data Analysis", layout="wide")

st.title("💪 Fitness Data Analysis App")

st.write("""
Upload your fitness tracking data (CSV format) and explore your performance trends.  
Your CSV should have columns like: `Date`, `Steps`, `Calories`, `Workout Duration`, `Heart Rate`, etc.
""")

# File uploader
uploaded_file = st.file_uploader("📤 Upload your fitness data CSV", type=["csv"])

if uploaded_file is not None:
    # Load data
    df = pd.read_csv(uploaded_file)

    # Basic cleanup
    df.columns = df.columns.str.strip()  # remove spaces in column names

    st.subheader("📋 Data Preview")
    st.dataframe(df.head())

    # Convert date if present
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    # Show basic stats
    st.subheader("📊 Summary Statistics")
    st.write(df.describe())

    # Column selection
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()

    if numeric_cols:
        st.subheader("📈 Visualizations")

        # Time-series trend
        if 'Date' in df.columns:
            selected_metric = st.selectbox("Select metric to view over time", numeric_cols)
            st.line_chart(df.set_index('Date')[selected_metric])

        # Correlation heatmap
        st.subheader("🔥 Correlation Heatmap")
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm', ax=ax)
        st.pyplot(fig)

        # Comparison plot
        st.subheader("⚖️ Compare Two Metrics")
        col1, col2 = st.columns(2)
        with col1:
            x_metric = st.selectbox("X-axis metric", numeric_cols, key="x")
        with col2:
            y_metric = st.selectbox("Y-axis metric", numeric_cols, key="y")

        fig2, ax2 = plt.subplots()
        sns.scatterplot(x=df[x_metric], y=df[y_metric], ax=ax2)
        plt.title(f"{x_metric} vs {y_metric}")
        st.pyplot(fig2)

    else:
        st.warning("No numeric columns found for visualization.")
else:
    st.info("Please upload a CSV file to get started.")

st.markdown("---")
st.caption("Made with ❤️ using Streamlit and Pandas")
