import sqlite3

conn = sqlite3.connect("restaurant.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reservations(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
phone TEXT,
date TEXT,
time TEXT,
guests INTEGER
)
""")

conn.commit()
conn.close()

print("Database created successfully")
