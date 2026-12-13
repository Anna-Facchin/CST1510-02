import sqlite3
from pathlib import Path
import pandas as pd



DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"

def connect_db(db_path=None):
    """Connect to the SQLite database. Returns a connection object."""
    if db_path is None:
        db_path = DB_PATH
    conn = sqlite3.connect(db_path)
    return conn


def get_data_as_dataframe(conn):
    """Load the first user-defined table into a pandas DataFrame."""
    table = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' "
        "AND name NOT LIKE 'sqlite_%' ORDER BY name LIMIT 1"
    ).fetchone()
    if table is None:
        return pd.DataFrame()

    EARTHQUAKE = table[0].replace('"', '""')
    return pd.read_sql_query(f'SELECT * FROM "{EARTHQUAKE}"', conn)


if __name__ == "__main__":
    # Test the database connection
    conn = connect_db()
    df = get_data_as_dataframe(conn)
    print(df.head())   
