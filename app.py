import streamlit as st
from resume_parser import extract_text
from ai_summary import generate_summary

st.title("AI HR Automation System")

uploaded_file = st.file_uploader("Upload Resume", type="pdf")

if uploaded_file:

    text = extract_text(uploaded_file)

    st.subheader("Resume Text")
    st.write(text)

    if st.button("Generate AI Summary"):

        summary = generate_summary(text)

        st.subheader("Candidate Summary")
        st.write(summary)