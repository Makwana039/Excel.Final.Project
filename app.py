import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Performance Dashboard")
st.write("Interactive Business Intelligence Dashboard")

st.sidebar.header("Upload Your Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload your sales CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.success("Dataset uploaded successfully!")

    st.subheader("Dataset Preview")
    st.dataframe(df.head(), use_container_width=True)

    st.subheader("Dataset Information")
    st.write(f"Total Records: {len(df)}")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric_columns:
        selected_column = st.selectbox(
            "Select a metric",
            numeric_columns
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total",
                f"{df[selected_column].sum():,.2f}"
            )

        with col2:
            st.metric(
                "Average",
                f"{df[selected_column].mean():,.2f}"
            )

        st.subheader("Data Visualization")

        chart = px.histogram(
            df,
            x=selected_column,
            title=f"Distribution of {selected_column}"
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

    else:
        st.warning("No numeric columns found.")

else:
    st.info("Please upload your sales CSV dataset to begin.")
