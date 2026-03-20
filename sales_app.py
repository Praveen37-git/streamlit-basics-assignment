import streamlit as st
import pandas as pd

# Task 1
st.title("Sales Dashboard")
st.subheader("A simple app to display sales data")
data = {
    'Product': ['Product A', 'Product B', 'Product C', 'Product D', 'Product E'],
    'Category': ['Electronics', 'Clothing', 'Electronics', 'Clothing', 'Home'],
    'Sales': [100, 150, 200, 250, 300]
}
df = pd.DataFrame(data)

# Task 2
category = st.sidebar.selectbox("Select Category", df['Category'].unique())
filtered_df = df[df['Category'] == category]
st.dataframe(filtered_df)
st.line_chart(filtered_df['Sales'])
