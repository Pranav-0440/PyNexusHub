from database.usage_logdb import log_usage
import sqlite3

conn = sqlite3.connect("database/usage_log.db")

cursor = conn.cursor()

# Show available tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables:", cursor.fetchall())

# Fetch and print recent logs
cursor.execute("SELECT * FROM usage ORDER BY timestamp DESC LIMIT 10")
rows = cursor.fetchall()

print("Recent Usage Logs:")
for row in rows:
    print(row)

conn.close()
