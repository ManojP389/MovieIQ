import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Model Performance",
    page_icon="📈",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent.parent

REPORT_PATH = BASE_DIR / "data" / "classification_report.csv"
CM_PATH = BASE_DIR / "data" / "confusion_matrix.csv"
FEATURE_PATH = BASE_DIR / "data" / "feature_importance.csv"

report = pd.read_csv(REPORT_PATH, index_col=0)

cm = np.loadtxt(CM_PATH, delimiter=",")

importance = pd.read_csv(FEATURE_PATH)

st.title("📈 Model Performance")

st.markdown("Evaluation metrics for the Random Forest model.")

st.divider()

c1, c2 = st.columns(2)

with c1:
    st.metric("Model", "Random Forest")

with c2:
    st.metric("Accuracy", "79.5%")


st.subheader("Classification Report")

st.dataframe(
    report.style.format("{:.2f}"),
    use_container_width=True
)


st.subheader("Confusion Matrix")

fig = px.imshow(
    cm,
    text_auto=True,
    color_continuous_scale="Blues",
    x=["Predicted Failure", "Predicted Success"],
    y=["Actual Failure", "Actual Success"]
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.subheader("Feature Importance")

fig = px.bar(
    importance,
    x="Importance",
    y="Feature",
    orientation="h",
    color="Importance",
    title="Feature Importance"
)

st.plotly_chart(
    fig,
    use_container_width=True
)