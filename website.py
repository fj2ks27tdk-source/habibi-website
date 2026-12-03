import streamlit as st
name = st.text_input("what's your name?")
age = st.text_input("how old are you?")
city = st.text_input("where do you live?")
if st.button("Submit"):
   st.write(f"Habibi, {name}, I love you, you are {age} years old and you live in {city}.")