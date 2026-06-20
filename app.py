import streamlit as st
from src.grammar import correct_grammar

st.set_page_config(page_title="AI Grammar Checker")

st.title("AI Grammar Checker")

user_text = st.text_area(
    "Enter your text",
    height=200
)

if st.button("Check Grammar"):
    if user_text:
        result = correct_grammar(user_text)

        st.subheader("Corrected Text")
        st.write(result)