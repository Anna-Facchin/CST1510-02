"""
pages/3_Manage.py - Week 11: add, edit and delete rows.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_db
from app_model.records import add_record, delete_record, get_data_as_dataframe, get_columns, load_csv, update_record
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage the data")
conn = connect_db()

df = get_data_as_dataframe(conn) 
if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

columns = get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

add_tab, edit_tab, delete_tab = st.tabs(["Add a record", "Edit a value", "Delete a record"])

with add_tab:
    with st.form("add_form"):
        values = {}
        for column in columns:
            if is_number[column]:
                values[column] = st.number_input(column, value=0.0)
            else:
                values[column] = st.text_input(column)
        if st.form_submit_button("Add record"):
            add_record(conn, values)
            st.success("Record added.")

with edit_tab:
    record_id = st.number_input("Record_id", min_value=1, step=1, key="edit_id")
    column = st.selectbox("Column to change", columns, key="edit_col")
    if is_number[column]:
        new_value = st.number_input("New value", value=0.0, key="edit_number")
    else:
        new_value = st.text_input("New value", key="edit_text")
    if st.button("Save change"):
        if update_record(conn, int(record_id), column, new_value):
            st.success("Updated.")
        else:
            st.error("No record has that id.")

with delete_tab:
    delete_id = st.number_input("Record_id of the record to delete", min_value=1, step=1, key="delete_id")
    sure = st.checkbox("Yes, delete it, please.")
    if st.button("Delete record", disabled=not sure):
        if delete_record(conn, int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No record has that id.")

conn.close()


