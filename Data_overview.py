import streamlit as st
import pandas as pd

st.title("Dataset Overview")

df = pd.read_csv("data/Unemployment in India.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head(100))

st.subheader("Dataset Shape")
st.write(df.shape)

st.subheader("Column Information")
st.write(df.dtypes)

st.subheader("Missing Values")
st.write(df.isnull().sum())

st.subheader("Basic Statistics")
st.write(df.describe())