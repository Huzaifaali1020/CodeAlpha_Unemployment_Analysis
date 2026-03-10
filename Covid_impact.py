import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Covid-19 Impact on Unemployment")

df = pd.read_csv("data/Unemployment in India.csv")
df.columns = df.columns.str.strip()
df["Date"] = pd.to_datetime(df["Date"])

fig = px.line(
    df,
    x="Date",
    y="Estimated Unemployment Rate (%)",
    color="Region",
    title="Unemployment Trend During Covid-19"
)

st.plotly_chart(fig)

st.markdown("""
### Observation

During the Covid-19 pandemic, unemployment rates increased sharply due to:

- Business closures
- Reduced economic activity
- Lockdowns and restrictions
""")