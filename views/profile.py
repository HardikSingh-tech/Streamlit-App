import streamlit as st
st.header('Profile')
col1,col2 = st.columns([1,3])
with col1:
    st.image('avatar.png',width=150)
with col2:
    st.write('Name: Hardik Singh')
    st.write('Email: hardiksingh1306@gmail.com')