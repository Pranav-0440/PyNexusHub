import sqlite3

def initialize_db():
    conn = sqlite3.connect("database/guests.db")
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS guests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            visits INTEGER DEFAULT 1,
            total_orders INTEGER DEFAULT 0
        )
    ''')
    
    conn.commit()
    conn.close()
    print("[SUCCESS] Database initialized.")

if __name__ == "__main__":
    initialize_db()
