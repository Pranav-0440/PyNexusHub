import sqlite3

conn = sqlite3.connect("database/guests.db")
cursor = conn.cursor()

# Drop old table (only if you're okay losing current guest data)
cursor.execute("DROP TABLE IF EXISTS guests")

# Recreate with correct structure
cursor.execute("""
CREATE TABLE guests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    visits INTEGER DEFAULT 1,
    last_visit TEXT
)
""")

conn.commit()
conn.close()
print("Table recreated successfully!")
