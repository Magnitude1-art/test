import streamlit as st


first_name = st.text_input("Enter your first name:")
st.write(f"Your first name is: {first_name}")

last_name = st.text_input("Enter your last name")
st.write(f"Your last name is: {last_name}")

full_name = first_name + " " + last_name
st.write(f"Your full name is: {full_name}")
