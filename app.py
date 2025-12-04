import streamlit as st 

st.title("simple devops dashboard")
st.write("this is your version 1.0")

name = st.text_input("your name here")
if name:
    st.success(f"hello, {name}!")

st.metric("builds","2") # Changed from 1 to 2