"""Interactive dashboard for the Project Gutenberg data.

Run from this folder:  streamlit run app.py
It needs gutenberg_cleaned.csv, which notebook.ipynb creates.
"""
import pandas as pd
import plotly.express as px
import streamlit as st

TIER_ORDER = ["Bronze", "Silver", "Gold", "Platinum"]

st.set_page_config(page_title="Gutenberg Analysis", layout="wide")
st.title("Project Gutenberg: what makes a book popular?")

df = pd.read_csv("gutenberg_cleaned.csv")

# Sidebar filters
st.sidebar.header("Filters")
tiers = st.sidebar.multiselect("Popularity tiers:", options=TIER_ORDER, default=TIER_ORDER)
top_languages = df["Language"].value_counts().index.tolist()
langs = st.sidebar.multiselect("Languages:", options=top_languages, default=top_languages[:5])

filtered_df = df[df["Tier"].isin(tiers) & df["Language"].isin(langs)]

if filtered_df.empty:
    st.warning("No books match these filters.")
    st.stop()

# Key numbers
m1, m2, m3 = st.columns(3)
m1.metric("Books shown", f"{len(filtered_df):,}")
m2.metric("Median downloads (30 days)", f"{filtered_df['Downloads'].median():,.0f}")
m3.metric("First year added", int(filtered_df["Year"].min()))

col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 10 books by downloads")
    fig1 = px.bar(filtered_df.nlargest(10, "Downloads"), x="Downloads", y="Title_Clean",
                  orientation="h", color="Tier", category_orders={"Tier": TIER_ORDER},
                  labels={"Downloads": "Downloads in the last 30 days", "Title_Clean": "Title"},
                  template="plotly_white")
    fig1.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig1, width="stretch")

with col2:
    st.subheader("Days online vs downloads")
    fig2 = px.scatter(filtered_df, x="Days_Online", y="Downloads", color="Tier",
                      category_orders={"Tier": TIER_ORDER}, hover_data=["Title_Clean", "Author"],
                      log_y=True, template="plotly_white",
                      labels={"Days_Online": "Days on Project Gutenberg",
                              "Downloads": "Downloads in the last 30 days (log scale)"})
    st.plotly_chart(fig2, width="stretch")

if st.checkbox("Show data table"):
    st.dataframe(filtered_df[["Title_Clean", "Author", "Language", "Year", "Downloads", "Tier"]])
