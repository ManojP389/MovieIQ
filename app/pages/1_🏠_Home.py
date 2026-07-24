import streamlit as st
import pandas as pd
from pathlib import Path

css_path = Path(__file__).resolve().parent.parent / "style.css"

with open(css_path) as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )   

st.set_page_config(layout="wide")

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_PATH = BASE_DIR / "data" / "movies.csv"

df = pd.read_csv(DATA_PATH)
# st.write(df.columns)
# print(df.columns)

st.title("🏠 Home")

st.markdown("""
### 🎯 Project Objective

MovieIQ is an end-to-end Machine Learning application that analyzes
movie characteristics and predicts whether a movie is likely to be
successful using Random Forest Classification.
""")
st.divider()
st.markdown("## MovieIQ Dashboard")

st.write(
"""
MovieIQ is a machine learning application that predicts
whether a movie is likely to be successful using
Random Forest Classification.
"""
)

st.divider()

total_movies = len(df)

success_movies = (df["success"] == 1).sum()

failure_movies = (df["success"] == 0).sum()

success_rate = success_movies / total_movies * 100

avg_budget = df["budget"].mean()

avg_revenue = df["revenue"].mean()

c1, c2, c3, c4 = st.columns(4)

c1.metric("🎬 Movies", total_movies)

c2.metric("✅ Success", success_movies)

c3.metric("❌ Failure", failure_movies)

c4.metric("📈 Success Rate", f"{success_rate:.1f}%")

st.divider()

a, b = st.columns(2)

a.metric("💰 Average Budget", f"${avg_budget:,.0f}")

b.metric("💵 Average Revenue", f"${avg_revenue:,.0f}")

left, right = st.columns(2)

with left:

    st.subheader("📁 Dataset Information")

    st.write("Total Records :", len(df))
    st.write("Features :", df.shape[1])
    st.write("Algorithm : Random Forest")
    st.write("Target Variable : Success")

with right:

    st.subheader("📌 Features Used")

    st.write("✔ Budget")
    st.write("✔ Popularity")
    st.write("✔ Runtime")
    st.write("✔ Vote Average")
    st.write("✔ Genre")