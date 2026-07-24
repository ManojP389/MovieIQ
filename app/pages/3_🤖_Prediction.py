import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ---------------- Page Configuration ----------------
st.set_page_config(
    page_title="Movie Success Prediction",
    page_icon="🎬",
    layout="wide"
)

# ---------------- Load Data ----------------
BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATA_PATH = BASE_DIR / "data" / "movies.csv"
MODEL_PATH = BASE_DIR / "models" / "random_forest.pkl"
ENCODER_PATH = BASE_DIR / "models" / "label_encoder.pkl"

df = pd.read_csv(DATA_PATH)

model = joblib.load(MODEL_PATH)
encoder = joblib.load(ENCODER_PATH)

# ---------------- Title ----------------
st.title("🤖 Movie Success Prediction")

st.markdown(
    """
Enter the movie details below to predict whether the movie
is likely to be **Successful** or **Unsuccessful**.
"""
)

st.divider()

# ---------------- Input Section ----------------
col1, col2 = st.columns(2)

with col1:

    budget = st.number_input(
        "💰 Budget ($)",
        min_value=0,
        value=10000000,
        step=1000000
    )

    popularity = st.number_input(
        "🔥 Popularity",
        min_value=0.0,
        value=50.0
    )

    runtime = st.number_input(
        "⏱ Runtime (minutes)",
        min_value=30,
        value=120
    )

with col2:

    vote_average = st.slider(
        "⭐ Vote Average",
        0.0,
        10.0,
        5.0
    )

    genre = st.selectbox(
        "🎭 Genre",
        sorted(df["genre"].unique())
    )

# Encode Genre
genre_encoded = encoder.transform([genre])[0]

# ---------------- Prediction ----------------
if st.button("🎯 Predict Movie Success", use_container_width=True):

    features = [[
        budget,
        popularity,
        runtime,
        vote_average,
        genre_encoded
    ]]

    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)[0]

    st.divider()

    if prediction == 1:

        st.success("🎉 The movie is likely to be **SUCCESSFUL**")

        st.progress(float(probability[1]))

        st.metric(
            "Prediction Confidence",
            f"{probability[1]*100:.2f}%"
        )

    else:

        st.error("⚠️ The movie is likely to **FAIL**")

        st.progress(float(probability[0]))

        st.metric(
            "Prediction Confidence",
            f"{probability[0]*100:.2f}%"
        )

    # ---------------- Input Summary ----------------
    st.divider()

    st.subheader("📋 Input Summary")

    summary = pd.DataFrame({
        "Feature": [
            "Budget",
            "Popularity",
            "Runtime",
            "Vote Average",
            "Genre"
        ],
        "Value": [
            budget,
            popularity,
            runtime,
            vote_average,
            genre
        ]
    })

    st.table(summary)

    # ---------------- Model Information ----------------
    st.divider()

    st.subheader("🤖 Model Information")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Algorithm", "Random Forest")
        st.metric("Accuracy", "79.5%")

    with c2:
        st.write("### Features Used")
        st.write("✔ Budget")
        st.write("✔ Popularity")
        st.write("✔ Runtime")
        st.write("✔ Vote Average")
        st.write("✔ Genre")

# ---------------- Footer ----------------
st.divider()

st.caption("🎬 MovieIQ Dashboard | Developed by P. Manoj Kumar")