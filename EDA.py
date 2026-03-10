import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Exploratory Data Analysis")

df = pd.read_csv("data/Unemployment in India.csv")
df.columns = df.columns.str.strip()

fig, ax = plt.subplots()
sns.histplot(df["Estimated Unemployment Rate (%)"], kde=True, ax=ax, color='red')
st.pyplot(fig)

st.subheader("Unemployment Rate by Region")

fig2, ax2 = plt.subplots()
sns.boxplot(x="Region", y="Estimated Unemployment Rate (%)", data=df, ax=ax2, color='green')

plt.xticks(rotation=45)

st.pyplot(fig2)