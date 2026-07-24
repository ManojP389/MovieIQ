import streamlit as st

st.set_page_config(
    page_title="MovieIQ",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🎬 MovieIQ")
st.subheader("Predictive Analytics on Film Success")

st.info(
    "Use the sidebar to navigate between Home, EDA, Prediction, and About."
)