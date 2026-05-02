import streamlit as st

## Add a title
st.title("Hello, Streamlit!")

## Add description
st.write("This is a simple Streamlit app to demonstrate how to create a web application using Python.")

## Add a name
name = st.text_input("Enter your name:")

## Display a greeting message
if name:
    st.write(f"Hello, {name}! Welcome to Streamlit!")
    
## Create a sample data frame

import pandas as pd

data = pd.DataFrame({
    'name':['Alice','Bob','Charlie'],
    'age':[25,30,35],
    'city':['New York','Los Angeles','Chicago']
})

st.dataframe(data)