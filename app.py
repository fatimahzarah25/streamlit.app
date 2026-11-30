import streamlit as st
import pandas as pd
import calendar
# page set up
st.set_page_config(page_title="Simple Sales Dashboard",page_icon="😒")
# Title the Dashbaord
st.title("Simple Sales Dashboard")
# load the dataset
data=pd.read_csv("sample_data2.csv")
st.write(data)
# data cleaning
#  sort the month name chronologically
month_order= list(calendar.month_abbr)[1:7]
# store the ordererd month in a column month_name
data['Month_name']=pd.Categorical(data['Month_name'],categories=month_order,ordered=True)
# SORT VALUES BY MONTH NAME
data=data.sort_values('Month_name')
# GET A TITLE FOR THE SOTED DATAFRAME
st.title('Monthly Data Overview')
st.dataframe(data)
# sidebar filter
# GET A FILTER THAT ENABLES YOU TO PICK ALL REGIONS OR INDIVIDUAL REGIONS
region_options = ['All'] + list(data['Region'].unique())
# GET A FILTER THAT ENABLES YOU TO PICK ALL MONTHS OR INDIVIDUAL MONTHS
month_options = ['All'] + month_order
region = st.sidebar.selectbox("Select Region", region_options)
month = st.sidebar.selectbox("Select Month", month_options)

# filter the data
data_filtered = data.copy()
if region != "All":
    data_filtered = data_filtered[data_filtered['Region']==region]

if month != "All":
    data_filtered = data_filtered[data_filtered['Month_name']==month]

# KPI
total_sales = data_filtered['Sales'].sum()
# PRINT THE TOTAL SALES VALUE
st.metric(label=f"Total Sales", value=f"${total_sales:,.2f}")
# charts 1
st.write('### Sales by Product Category')
chart1_data= data_filtered.groupby('Product_category')['Sales'].sum()
st.bar_chart(chart1_data)
# charts 2 - line chart
st.write('### Sales Trend Over Time')
chart2_data= data_filtered.groupby('Month_name')['Sales'].sum()
st.line_chart(chart2_data)