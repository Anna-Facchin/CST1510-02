""" 
main script to load data and display records.
"""
# Load the data into SQLIte
from app_model.db import connect_db
from app_model.users import register_user, login_user
from app_model.records import load_csv, get_data_as_dataframe


if __name__ == "__main__":
    conn = connect_db() # connect to the database

    df = get_data_as_dataframe(conn) # get the data as a dataframe
    print(df.head()) # print the first 5 rows of the dataframe

