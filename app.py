import pandas as pd
import streamlit as st
st.title('Interactive Dashboard')
df=pd.read_csv('sample_data.csv')
st.dataframe(df)
st.bar_chart(df.set_index('month')['sales'])