import streamlit as st

st.title("CareShift Insights")
st.write("Healthcare shift analytics dashboard")

uploaded_file = st.file_uploader("Upload a CSV timesheet", type=["csv"])

if uploaded_file:
    st.success("File uploaded successfully!")
