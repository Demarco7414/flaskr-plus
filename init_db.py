import sqlite3

connection = sqlite3.connect('flaskr.db')

with connection:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS entries (
            if INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            text TEXT NOT NULL
        );
    """)

print("Database initialized successfully!")