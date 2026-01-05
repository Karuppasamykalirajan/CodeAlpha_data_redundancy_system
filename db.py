import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("data.db")
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT,
    hash TEXT UNIQUE
)
""")

conn.commit()
