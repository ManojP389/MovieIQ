# import streamlit as st
# import pandas as pd
# import plotly.express as px
# from pathlib import Path

# st.set_page_config(layout="wide")

# BASE_DIR = Path(__file__).resolve().parent.parent.parent
# DATA_PATH = BASE_DIR / "data" / "movies.csv"

# df = pd.read_csv(DATA_PATH)

# st.title("📊 Exploratory Data Analysis")
# st.markdown("Interactive exploration of the MovieIQ dataset")

# st.divider()

# st.sidebar.header("Filters")

# genre = st.sidebar.selectbox(
#     "Genre",
#     ["All"] + sorted(df["genre"].unique().tolist())
# )

# vote = st.sidebar.slider(
#     "Minimum Vote Average",
#     0.0,
#     10.0,
#     0.0
# )


# filtered = df.copy()

# if genre != "All":
#     filtered = filtered[filtered["genre"] == genre]

# filtered = filtered[
#     filtered["vote_average"] >= vote
# ]

# fig = px.scatter(
#     filtered,
#     x="budget",
#     y="revenue",
#     color="success",
#     hover_data=["genre"],
#     title="Budget vs Revenue"
# )

# st.plotly_chart(fig, use_container_width=True)


# genre_count = (
#     filtered["genre"]
#     .value_counts()
#     .reset_index()
# )

# genre_count.columns = ["Genre","Count"]

# fig = px.bar(
#     genre_count,
#     x="Genre",
#     y="Count",
#     title="Genre Distribution"
# )

# st.plotly_chart(fig, use_container_width=True)


# fig = px.pie(
#     filtered,
#     names="success",
#     title="Movie Success Distribution"
# )

# st.plotly_chart(fig, use_container_width=True)


# corr = filtered[
#     [
#         "budget",
#         "revenue",
#         "popularity",
#         "runtime",
#         "vote_average",
#         "success"
#     ]
# ].corr()

# fig = px.imshow(
#     corr,
#     text_auto=True,
#     color_continuous_scale="RdBu_r",
#     title="Correlation Heatmap"
# )

# st.plotly_chart(fig, use_container_width=True)

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import ast

st.set_page_config(page_title="EDA Dashboard", layout="wide")

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_PATH = BASE_DIR / "data" / "movies.csv"

df = pd.read_csv(DATA_PATH)

# ---------- Preprocessing ----------
if "genre" not in df.columns:

    def extract_genre(x):
        genres = ast.literal_eval(x)
        return genres[0]["name"] if genres else "Unknown"

    df["genre"] = df["genres"].apply(extract_genre)

if "success" not in df.columns:
    df["success"] = (df["revenue"] > df["budget"]).astype(int)

# ---------- Title ----------
st.title("📊 Exploratory Data Analysis Dashboard")
st.markdown("Analyze movie trends using interactive charts.")

st.divider()

st.sidebar.header("Filters")

selected_genre = st.sidebar.selectbox(
    "Genre",
    ["All"] + sorted(df["genre"].unique().tolist())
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

c1, c2, c3 = st.columns(3)

c1.metric(
    "Movies",
    len(filtered)
)

c2.metric(
    "Average Revenue",
    f"${filtered['revenue'].mean():,.0f}"
)

c3.metric(
    "Average Budget",
    f"${filtered['budget'].mean():,.0f}"
)

fig = px.scatter(
    filtered,
    x="budget",
    y="revenue",
    # color="success",
    color=filtered["success"].replace({
    1:"Successful",
    0:"Failure"
}),
    hover_name="genre",
    title="Budget vs Revenue"
)

fig = px.scatter(

    filtered,

    x="budget",

    y="revenue",

    hover_data=[
        "runtime",
        "vote_average",
        "genre"
    ],

    color=filtered["success"].replace({
        1:"Successful",
        0:"Failure"
    })
)

st.plotly_chart(
    fig,
    use_container_width=True
)

left, right = st.columns(2)

genre_df = (
    filtered["genre"]
    .value_counts()
    .reset_index()
)

genre_df.columns = ["Genre", "Movies"]

fig = px.bar(
    genre_df,
    x="Genre",
    y="Movies",
    title="Genre Distribution"
)

left.plotly_chart(
    fig,
    use_container_width=True
)

# fig = px.pie(
#     filtered,
#     names="success",
#     title="Movie Success Distribution"
# )

success_df = (
    filtered["success"]
    .replace({
        1:"Successful",
        0:"Failure"
    })
    .value_counts()
    .reset_index()
)

success_df.columns = ["Status","Movies"]

fig = px.pie(
    success_df,
    names="Status",
    values="Movies",
    hole=0.45,
    title="Movie Success Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

right.plotly_chart(
    fig,
    use_container_width=True
)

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

# fig = px.imshow(
#     corr,
#     text_auto=True,
#     color_continuous_scale="RdBu_r",
#     title="Correlation Heatmap"
# )
fig.update_layout(
    height=650,
    title_x=0.5
)

st.plotly_chart(
    fig,
    use_container_width=True
)