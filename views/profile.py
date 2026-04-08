import streamlit as st
import pandas as pd
st.header('Profile')
col1,col2 = st.columns([1,3])
with col1:
    st.image('avatar.png',width=150)
with col2:
    st.write('Name: Hardik Singh')
    st.write('Email: hardiksingh1306@gmail.com')
st.divider()
data = {
    "Level": ["10th", "12th", "Graduation 1st year","Graduation 2nd year"],
    "Board/University": ["CBSE", "CBSE", "ABES Engineering College","ABES Engineering College"],
    "Year": ["2021", "2023", "2024","2025"],
    "CGPA": ["85%", "88%", "8.2","8.090"]
}

df = pd.DataFrame(data)

# Display table
st.table(df)
