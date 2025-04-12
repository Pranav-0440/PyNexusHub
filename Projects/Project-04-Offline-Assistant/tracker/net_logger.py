import sys
import os

# Add the parent directory (project root) to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from database.usage_logdb import init_db, log_usage
import time

# Initialize the database and ensure the table exists
init_db()

print("📡 Starting network usage logging...\nPress Ctrl+C to stop.\n")

try:
    while True:
        upload = 1.23  # Simulated data
        download = 4.56
        log_usage(upload, download)
        print("Logged successfully.")
        time.sleep(5)
except KeyboardInterrupt:
    print("\n🛑 Logging stopped.")

