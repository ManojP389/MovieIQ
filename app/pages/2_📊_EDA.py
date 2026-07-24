import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import ast

st.set_page_config(
    page_title="EDA Dashboard",
    layout="wide"
)

# -------------------------------
# Load Dataset
# -------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_PATH = BASE_DIR / "data" / "movies.csv"

df = pd.read_csv(DATA_PATH)

# -------------------------------
# Data Preprocessing
# -------------------------------
if "genre" not in df.columns:

    def extract_genre(x):
        genres = ast.literal_eval(x)
        return genres[0]["name"] if genres else "Unknown"

    df["genre"] = df["genres"].apply(extract_genre)

if "success" not in df.columns:
    df["success"] = (df["revenue"] > df["budget"]).astype(int)

# -------------------------------
# Page Title
# -------------------------------
st.title("📊 Exploratory Data Analysis Dashboard")
st.markdown("Analyze movie trends using interactive visualizations.")

st.divider()

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Filters")

selected_genre = st.sidebar.selectbox(
    "Genre",
    ["All"] + sorted(df["genre"].unique())
)

vote_filter = st.sidebar.slider(
    "Minimum Vote Average",
    0.0,
    10.0,
    0.0
)

runtime_filter = st.sidebar.slider(
    "Maximum Runtime",
    int(df["runtime"].min()),
    int(df["runtime"].max()),
    int(df["runtime"].max())
)

# -------------------------------
# Apply Filters
# -------------------------------
filtered = df.copy()

if selected_genre != "All":
    filtered = filtered[
        filtered["genre"] == selected_genre
    ]

filtered = filtered[
    filtered["vote_average"] >= vote_filter
]

filtered = filtered[
    filtered["runtime"] <= runtime_filter
]

# -------------------------------
# KPI Cards
# -------------------------------
c1, c2, c3 = st.columns(3)

c1.metric(
    "🎬 Movies",
    len(filtered)
)

c2.metric(
    "💰 Average Revenue",
    f"${filtered['revenue'].mean():,.0f}"
)

c3.metric(
    "💵 Average Budget",
    f"${filtered['budget'].mean():,.0f}"
)

st.divider()

# -------------------------------
# Scatter Plot
# -------------------------------
scatter_fig = px.scatter(
    filtered,
    x="budget",
    y="revenue",
    color=filtered["success"].replace({
        1: "Successful",
        0: "Failure"
    }),
    hover_data=[
        "genre",
        "runtime",
        "vote_average"
    ],
    title="Budget vs Revenue"
)

st.plotly_chart(
    scatter_fig,
    use_container_width=True
)

# -------------------------------
# Genre & Success Charts
# -------------------------------
left, right = st.columns(2)

genre_df = (
    filtered["genre"]
    .value_counts()
    .reset_index()
)

genre_df.columns = [
    "Genre",
    "Movies"
]

genre_fig = px.bar(
    genre_df,
    x="Genre",
    y="Movies",
    title="Genre Distribution",
    color="Movies"
)

left.plotly_chart(
    genre_fig,
    use_container_width=True
)

success_df = (
    filtered["success"]
    .replace({
        1: "Successful",
        0: "Failure"
    })
    .value_counts()
    .reset_index()
)

success_df.columns = [
    "Status",
    "Movies"
]

success_fig = px.pie(
    success_df,
    names="Status",
    values="Movies",
    hole=0.45,
    title="Movie Success Distribution"
)

right.plotly_chart(
    success_fig,
    use_container_width=True
)

# -------------------------------
# Correlation Heatmap
# -------------------------------
corr = filtered[
    [
        "budget",
        "revenue",
        "popularity",
        "runtime",
        "vote_average",
        "success"
    ]
].corr()

heatmap_fig = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale="RdBu_r",
    title="Correlation Heatmap"
)

heatmap_fig.update_layout(
    height=650,
    title_x=0.5
)

st.plotly_chart(
    heatmap_fig,
    use_container_width=True
)

# -------------------------------
# Key Insights
# -------------------------------
st.divider()

st.subheader("📌 Key Insights")

st.info("""
• Higher-budget movies generally generate higher revenue.

• Successful movies tend to have better popularity scores.

• Revenue has the strongest positive correlation with budget.

• Vote Average has a weak correlation with movie success.

• Interactive filters allow exploration by genre, runtime, and vote average.
""")
