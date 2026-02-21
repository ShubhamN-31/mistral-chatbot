import streamlit as st 
from google import genai

API_KEY = "AIzaSyCm9FF0JwttSKY0j1Mgq39Th3sMnnMhBtE"
client = genai.Client(api_key=API_KEY)

st.header("My first app")
t=st.text_input("Input : ")

if st.button("Generate"):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=["translate this sentence in spanish",t]
    )
    st.success("Response Generated")
    st.write(response.text)