import streamlit as st
import google.generativeai as genai

API_KEY = "YOUR_API_KEY"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")

st.header("My first app")
t = st.text_input("Input : ")
author = st.text_input("Author style:")

if st.button("Generate"):
    response = model.generate_content(
        f"Generate a story about {t} in the style of {author}"
    )
    st.success("Response Generated")
    st.write(response.text)