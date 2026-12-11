def create_users_table(conn):
      """Create the users table if it doesn't exist."""
      cursor = conn.cursor()
      cursor.execute('''
                  CREATE TABLE IF NOT EXISTS users (
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  username TEXT NOT NULL UNIQUE,
                  password_hash TEXT NOT NULL
                  )
      ''')
      conn.commit()