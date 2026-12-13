"""
pages/1_Data.py - Week 11: look at the data, search it and sort it.
"""

import streamlit as st
from app_model.db import connect_db
from app_model.records import load_csv, get_data_as_dataframe
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn = connect_db()

if not st.session_state.logged_in:
    st.warning("Please log in to see this page.")
    st.stop()
else:
    st.success(f"You are logged in!")

df = get_data_as_dataframe(conn)

st.dataframe(df)

selected_mag_value = st.slider("Select a value", min_value=1, max_value=10, value=3)
if selected_mag_value:
    filtered_df = df[df['mag'] >= selected_mag_value]
    st.write(f"Records with magnitude greater than or equal to {selected_mag_value}:")
    st.dataframe(filtered_df)

low, high = float(df["mag"].min()), float(df["mag"].max())
chosen = st.slider("mag range", low, high, (low, high))
df = df[df["mag"].between(*chosen)]
st.write(f"Records with magnitude between {chosen[0]} and {chosen[1]}:")
st.dataframe(df)

