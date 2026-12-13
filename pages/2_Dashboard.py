"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""

import streamlit as st

from app_model.db import connect_db
from app_model.records import get_data_as_dataframe
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
conn = connect_db()
df = get_data_as_dataframe(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by:", text_columns) # (text column)
value = st.sidebar.selectbox("Measure:", number_columns) # (number column)

# filter
choices = sorted(df[category].dropna().unique())
options = ["Select all"] + choices

chosen = st.sidebar.multiselect(f"Show these {category}:", options, default=["Select all"]) # value to filter by

if "All" in chosen:
    options = choices

    df = df[df[category].isin(chosen)].dropna(subset=[value])


if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

if "Select all" not in chosen:

    df = df[df[category].isin(chosen)]


# headline numbers
c1, c2, c3, c4 = st.columns(4)
c1.metric("Records", len(df)) 
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())
c4.metric(f"Lowest {value}", df[value].min())


# charts
left, right = st.columns(2)
left.subheader(f"Records per {category}")
left.bar_chart(df[category].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())


st.subheader(f"Range of {value} by {category}")

min_val, max_val = st.slider(
    f"Select {value} range",
    min_value=float(df[value].min()),
    max_value=float(df[value].max()),
    value=(
        float(df[value].min()),
        float(df[value].max())
    )
)

filtered_df = df[
    (df[value] >= min_val) &
    (df[value] <= max_val)
]

st.write(f"{len(filtered_df)} records found")

st.dataframe(filtered_df[[category, value]])




