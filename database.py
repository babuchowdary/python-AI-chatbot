import sqlite3
from datetime import datetime
import os
DB_FOLDER = "data"
DB_FILE = os.path.join(DB_FOLDER, "chatbot.db")

def create_database():
    os.makedirs(DB_FOLDER, exist_ok=True)
    
    connection = sqlite3.connect(DB_FILE)
    
    cursor = connection.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users ( 
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            username TEXT UNIQUE, 
            password TEXT
        )  
    """)
    
    cursor.execute("""
        
        CREATE TABLE IF NOT EXISTS message (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            role TEXT,
            message TEXT,
            timestamp TEXT 
        )
    """)
    
    connection.commit()
    connection.close()
    
def create_user(username, password):
        try:
            connection = sqlite3.connect(DB_FILE)
            cursor = connection.cursor()
            
            cursor.execute( 
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            
            connection.commit()
            connection.close()
            
            return True
        
        except sqlite3.IntegrityError:
            return False
        
def check_user(username, password):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    
    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )
    
    result = cursor.fetchone()
    
    connection.close()
    
    return result is not None

def save_message(username, role, message):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    
    cursor.execute(
        """
        INSERT INTO message
        (username, role, message, timestamp)
        VALUES (?, ?, ?, ?)
        """,
        
        (
            username,
            role,
            message,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )
    
    connection.commit()
    connection.close()
    
def get_messages(username):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    
    cursor.execute(
        """
        
        SELECT role, message
        FROM message
        WHERE username=?
        ORDER BY id
        """,
        (username,)
    )
    
    messages = cursor.fetchall()
    
    connection.close()
    
    return messages

def clear_message(username):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()


    cursor.execute(
        "DELETE FROM message WHERE username=?",
        (username,)
    )

    connection.commit()
    connection.close()