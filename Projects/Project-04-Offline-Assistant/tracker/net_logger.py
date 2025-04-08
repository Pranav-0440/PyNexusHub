# tracker/net_logger.py

import psutil
import time
import csv
from datetime import datetime
import os

# Constants
LOG_INTERVAL = 60  # in seconds
CSV_FILE = "logs/usage.csv"

# Ensure log directory exists
os.makedirs("logs", exist_ok=True)

def get_network_usage():
    counters = psutil.net_io_counters()
    return counters.bytes_sent, counters.bytes_recv

def log_to_csv(timestamp, upload, download):
    file_exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Timestamp", "Upload (MB)", "Download (MB)"])
        writer.writerow([timestamp, f"{upload:.2f}", f"{download:.2f}"])

def main():
    print("📡 PGX Data Logger Started...")
    last_sent, last_recv = get_network_usage()

    try:
        while True:
            time.sleep(LOG_INTERVAL)
            current_sent, current_recv = get_network_usage()

            upload_mb = (current_sent - last_sent) / (1024 * 1024)
            download_mb = (current_recv - last_recv) / (1024 * 1024)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            log_to_csv(timestamp, upload_mb, download_mb)

            print(f"[{timestamp}] Upload: {upload_mb:.2f} MB | Download: {download_mb:.2f} MB")

            last_sent, last_recv = current_sent, current_recv

    except KeyboardInterrupt:
        print("\n🛑 PGX Logger Stopped.")

if __name__ == "__main__":
    main()

