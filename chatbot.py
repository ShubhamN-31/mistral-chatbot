import streamlit as st
from mistralai import Mistral

st.title("🤖 Mistral Chatbot")

MISTRAL_API_KEY = st.secrets["MISTRAL"]["api_key"]
client = Mistral(api_key=MISTRAL_API_KEY)

user_input = st.text_input("Enter your message:")

if st.button("Generate"):

    if user_input:

        try:
            response = client.chat.complete(
                model="mistral-small-latest",
                messages=[
                    {"role": "user", "content": user_input}
                ]
            )

            reply = response.choices[0].message.content
            st.write(reply)

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a message first.")