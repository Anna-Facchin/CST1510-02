from pathlib import Path
import sqlite3
import pandas as pd
from app_model.db import connect_db

PATH = Path(__file__).parent.parent / "DATA" / "raw.csv"


def load_csv(conn, csv_path=PATH):
    """Load a CSV file into database."""
    df = pd.read_csv(csv_path)
    df.to_sql('EARTHQUAKE', conn, if_exists='replace', index=False)
    return True, "CSV data loaded into database."

def get_data_as_dataframe(conn):
    """Retrieve all data from the EARTHQUAKE table as a pandas Dataframe."""
    query = "SELECT * FROM EARTHQUAKE"
    df = pd.read_sql_query(query, conn)
    return df 

if __name__ == "__main__":
    # Test the database connection
    conn = connect_db()
    df = get_data_as_dataframe(conn)
    print(df.head())