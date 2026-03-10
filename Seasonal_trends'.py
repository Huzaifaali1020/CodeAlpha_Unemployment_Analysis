import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Seasonal Trends in Unemployment")

df = pd.read_csv("data/Unemployment in India.csv")

df.columns = df.columns.str.strip()
df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month

fig, ax = plt.subplots()

sns.lineplot(
    x="Month",
    y="Estimated Unemployment Rate (%)",
    data=df,
    ax=ax
)

st.pyplot(fig)

st.markdown("""
### Insight

Certain months show higher unemployment due to:

- Seasonal industries
- Temporary job contracts
- Agricultural cycles
""")