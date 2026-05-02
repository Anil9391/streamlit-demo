## Building a Complete Mini Application with Streamlit

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Title and description
st.title("New Data Visualization App")
st.write("Upload a CSV file to visualize the data.")

## Upload CSV file
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # Read the CSV file
    df = pd.read_csv(uploaded_file)

    # Display the data preview
    st.write("Data Preview:")
    st.dataframe(df.head())
    
    
    ## Choose Metric for Analysis
    metric = st.selectbox("Select a metric for analysis", df.columns)
    
    # Calaculate total
    total = df[metric].sum()
    st.write(f"Total {metric}: {total}")
    
    ## Aggregate data by a categorical column
    categorical_column = st.selectbox("Select a categorical column for aggregation", df.columns)
    
    if st.button("Aggregate Data"):
        aggregated_data = df.groupby(categorical_column)[metric].sum().reset_index()
        st.write("Aggregated Data:")
        st.dataframe(aggregated_data)
        
        # Bar chart
        st.subheader("Bar Chart")
        fig, ax = plt.subplots()
        ax.bar(aggregated_data[categorical_column], aggregated_data[metric], color='orange')
        ax.set_title(f"Total {metric} by {categorical_column}")
        ax.set_xlabel(categorical_column)
        ax.set_ylabel(f"Total {metric}")
        plt.xticks(rotation=45)
        st.pyplot(fig)
        
else:    st.info("Please upload a CSV file to get started.")    

   