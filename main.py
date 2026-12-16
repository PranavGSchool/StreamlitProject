import streamlit as st
import random


st.title("The Awesome Number Generator")
st.caption("Hari is a chud")

with st.container(horizontal=True):
    button = st.button("This number represents how much of a chud hari is, it is a random number from 1-100")

if button:
    number = random.randint(80, 100)
    st.title(number)