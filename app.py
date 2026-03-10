import streamlit as st
st.sidebar.markdown("##Developer")
st.sidebar.write("Huzaifa Ali")

st.set_page_config(
    page_title="Unemployment Analysis Dashboard",
    layout="wide"
)

st.title("Unemployment Rate Analysis Dashboard")

st.markdown("""
### Project Overview

This project analyzes unemployment rate trends using Python.

Objectives:
- Analyze unemployment rate data
- Perform data cleaning and exploration
- Visualize unemployment trends
- Study the impact of Covid-19
- Identify seasonal patterns
- Provide policy insights

Use the sidebar to navigate through different sections.
""")

st.image("data/covid.jpg", width=600)

