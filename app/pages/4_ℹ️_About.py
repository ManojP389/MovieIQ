import streamlit as st

st.set_page_config(page_title="About", layout="wide")

st.title("ℹ️ About MovieIQ")

st.markdown("""
## 🎬 MovieIQ – Predictive Analytics on Film Success

MovieIQ is an end-to-end Machine Learning project developed to predict
whether a movie is likely to be successful based on its characteristics.

The project combines:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Statistical Testing
- Machine Learning
- Interactive Streamlit Dashboard
""")

st.divider()

st.header("📌 Problem Statement")

st.write("""
Predict whether a movie will be successful using
Budget, Popularity, Runtime, Vote Average and Genre.
""")

st.divider()

st.header("🛠 Technologies Used")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
- Python
- Pandas
- NumPy
- Scikit-Learn
- Plotly
""")

with col2:
    st.markdown("""
- Streamlit
- Matplotlib
- Seaborn
- Joblib
""")

st.divider()

st.header("🤖 Machine Learning Model")

st.info("""
Random Forest Classifier
""")

st.write("""
The model was trained to classify movies into:

• Successful

• Unsuccessful
""")

st.divider()

st.header("📊 Model Performance")

st.metric("Accuracy", "79.5%")

st.success("The model performs well on unseen movies.")

st.divider()

st.header("👨‍💻 Developed By")

st.write("**P. Manoj Kumar**")

st.write("Computer Science Engineering")

st.write("Business Intelligence | Data Analytics | Machine Learning")