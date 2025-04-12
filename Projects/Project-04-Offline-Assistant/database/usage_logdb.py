import sqlite3
from datetime import datetime

DB_PATH = "database/usage_log.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usage (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            upload_mb REAL NOT NULL,
            download_mb REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def log_usage(upload_mb, download_mb):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO usage (timestamp, upload_mb, download_mb)
        VALUES (?, ?, ?)
    ''', (now, upload_mb, download_mb))
    conn.commit()
    conn.close()
