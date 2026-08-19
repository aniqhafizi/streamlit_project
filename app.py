import streamlit as st

st.title("My Streamlit App")
st.write("Welcome to my Streamlit application! This is a simple app to demonstrate the capabilities of Streamlit.")

name = st.text_input("Enter your name:")

if st.button("Submit"):
    st.success(f"Hello, {name}! Nice to meet you.")
