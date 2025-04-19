# database/setup_database.py

import sqlite3
import os

DB_PATH = os.path.join("database", "guests.db")

def setup_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Guests Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS guests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        visits INTEGER DEFAULT 1,
        last_visit TEXT
    )
    """)

    # Orders Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        guest_id INTEGER,
        order_date TEXT,
        items TEXT,
        total REAL,
        discount REAL,
        final_total REAL,
        FOREIGN KEY (guest_id) REFERENCES guests(id)
    )
    """)

    conn.commit()
    conn.close()
    print("✅ Database tables ensured.")

if __name__ == "__main__":
    setup_database()
