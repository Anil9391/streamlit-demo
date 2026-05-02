import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Data Visualization with Streamlit")

# Upload CSV
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:

    # Read file
    df = pd.read_csv(uploaded_file)

    # Preview
    st.write("Data Preview:")
    st.dataframe(df.head())

    # Missing values
    if st.checkbox("Show missing values"):
        st.write(df.isnull().sum())

    if st.checkbox("Drop missing values"):
        df = df.dropna()
        st.write("Cleaned Data:")
        st.dataframe(df.head())

    # Analysis
    st.subheader("Data Analysis")
    st.write(df.describe())

    # Select numeric columns
    numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns.tolist()

    if numeric_columns:

        selected_column = st.selectbox(
            "Select a column for visualization",
            numeric_columns
        )

        # Histogram
        st.subheader("Histogram")

        fig, ax = plt.subplots()

        ax.hist(df[selected_column], bins=20,
                color='blue', edgecolor='black')

        ax.set_title(f"Distribution of {selected_column}")
        ax.set_xlabel(selected_column)
        ax.set_ylabel("Frequency")

        st.pyplot(fig)

else:
    st.info("Please upload a CSV file.")