import streamlit as st
import pandas as pd

st.title("CSV Data Analyzer & Grapher")

# Step 1: File Uploader Widget
uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

if uploaded_file is not None:
    # Step 2: Extract Data into a Pandas DataFrame
    df = pd.read_csv(uploaded_file)
    
    # Step 3: Show Raw Data Preview
    st.subheader("Data Preview")
    st.dataframe(df.head()) # Shows the first 5 rows
    
    # Step 4: Extract Column Names for User Selection
    all_columns = df.columns.tolist()
    
    st.subheader("Generate Graphs")
    
    # Let the user pick columns for X and Y axes
    x_axis = st.selectbox("Select X-axis column", all_columns)
    y_axis = st.multiselect("Select Y-axis column(s)", all_columns)
    
    # Step 5: Render the Graph if columns are selected
    if x_axis and y_axis:
        # Create a new dataframe optimized for charting
        chart_data = df.set_index(x_axis)[y_axis]
        
        st.write(f"Line Chart of {', '.join(y_axis)} over {x_axis}")
        st.line_chart(chart_data)
        
        # Alternative chart type option
        if st.checkbox("Show as Bar Chart instead"):
            st.bar_chart(chart_data)
            
else:
    st.info("💡 Please upload a CSV file to get started.")
