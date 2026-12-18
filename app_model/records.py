from pathlib import Path
import sqlite3
import pandas as pd


PATH = Path(__file__).parent.parent / "DATA" / "raw.csv"


def load_csv(conn, csv_path=PATH):
    """Load a CSV file into database."""
    df = pd.read_csv(csv_path)
    df.to_sql('EARTHQUAKE', conn, if_exists='replace', index=False)
    return True, "CSV data loaded into database."

def get_data_as_dataframe(conn):
    """Retrieve all data from the EARTHQUAKE table as a pandas Dataframe."""
    query = "SELECT rowid AS record_id, * FROM EARTHQUAKE" # changed the row id to record id
    df = pd.read_sql_query(query, conn)
    return df 


def get_columns(conn):
    """The column names of the records table."""
    cur = conn.cursor()
    cur.execute("SELECT * FROM EARTHQUAKE LIMIT 0")
    return [column[0] for column in cur.description]



def count_records(conn):
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM EARTHQUAKE")
    return cur.fetchone()[0]


def _check_column(conn, column):
    """A ? can protect a value but not a column NAME, so names are checked against the real list."""
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text):
    """Rows where a column contains some text."""
    _check_column(conn, column)
    sql = f"SELECT rowid AS row_id, * FROM EARTHQUAKE WHERE {column} LIKE ?"
    return pd.read_sql(sql, conn, params=(f"%{text}%",))


def add_record(conn, values):
    """INSERT one row. 'values' is a dictionary {column: value}."""
    for column in values:
        _check_column(conn, column)
    names = ", ".join(values)
    marks = ", ".join("?" for _ in values)
    cur = conn.cursor()
    cur.execute(f"INSERT INTO EARTHQUAKE ({names}) VALUES ({marks})", tuple(values.values()))
    conn.commit()


def update_record(conn, row_id, column, value):
    """UPDATE one value in one row. Returns how many rows changed (0 if the row_id does not exist)."""
    _check_column(conn, column)
    cur = conn.cursor()
    cur.execute(f"UPDATE EARTHQUAKE SET {column} = ? WHERE rowid = ?", (value, row_id))
    conn.commit()
    return cur.rowcount


def delete_record(conn, row_id):
    """DELETE one row. Returns how many rows were deleted."""
    cur = conn.cursor()
    cur.execute(f"DELETE FROM EARTHQUAKE WHERE rowid = ?", (row_id,))
    conn.commit()
    return cur.rowcount


if __name__ == "__main__":
    # Test the database connection
    df = pd.read_csv(PATH)
    conn = sqlite3.connect(":memory:")  # in-memory database for testing
    load_csv(conn, PATH)
  
    print(df.head())
