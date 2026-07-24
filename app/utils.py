import streamlit as st

def sidebar():

    st.sidebar.image(
        "https://img.icons8.com/color/96/movie-projector.png",
        width=90
    )

    st.sidebar.title("MovieIQ")

    st.sidebar.success(
        "Predictive Analytics on Film Success"
    )