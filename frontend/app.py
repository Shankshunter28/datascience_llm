import streamlit as st
import requests

st.title("Data Science AI Agent")

question = st.text_input("Ask a data science question")

if st.button("Ask"):

    response = requests.get(
        "http://127.0.0.1:8000/ask",
        params={"question": question}
    )

    result = response.json()

    st.write(result["response"])