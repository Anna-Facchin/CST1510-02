import bcrypt
import sqlite3
from app_model.db import connect_db

def generate_hash(password):
    #Hash the password
        binary_password = password.encode('utf-8') #convert the password to bytes
        salt = bcrypt.gensalt() #generate 
        hashed = bcrypt.hashpw(binary_password, salt)
        return(hashed.decode('utf-8')) # return the hased password as a string

def is_valid_hash(password, hashed):
      """Check if the password matches the hashed password. Returns True or False."""
      return bcrypt.checkpw(password.encode('utf-8'),hashed.encode('utf-8'))

def add_user_to_db(conn,user_name, password):
      cursor = conn.cursor()
      cursor.execute("INSERT INTO users (username, password_hash) VALUES (?,?)", (user_name, generate_hash(password)))
      conn.commit()
      return True, "User added to database."

def register_user(conn, username, password):
      """Add a new user. Returns (True or False, a message)."""
      username = username.strip()
      if username == "" or"," in username:
            return False, "Username cannot be empty or contain commas."
      if len(password) < 8:
            return False, "Password must be at least 8 characters long."

      cursor = conn.cursor()

      cursor.execute(
       "SELECT * FROM users WHERE LOWER(username) = LOWER(?)",
    (username,)
      )

      if cursor.fetchone():
            return False, "Username already exists."

      add_user_to_db(conn, username, password) # add the user to the database
      return True, "User registered successfully."

def get_user_by_username(conn,username):
      """Retrieve a user by username. Returns (Id, username, passaword_hash) or None."""
      cursor = conn.cursor()
      cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
      return cursor.fetchone()

def login_user(conn, username, password):
      """Check a user and password. Returns (True or False, a message)."""
      id, username, stored_hash = get_user_by_username(conn, username) # retieve the user from the database
      if username.lower() == username.strip().lower():
            if is_valid_hash(password, stored_hash):
                  return True, "Welcome back!"
      return False, "Wrong username or password."











