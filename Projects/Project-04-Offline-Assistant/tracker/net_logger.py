import psutil
import time
import csv
import os
from datetime import datetime

LOG_FILE = "logs/usage.csv"
LOG_INTERVAL = 60  # log every 60 seconds

def init_csv():
    if not os.path.exists("logs"):
        os.makedirs("logs")
    if not os.path.isfile(LOG_FILE):
        with open(LOG_FILE, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Upload (MB)", "Download (MB)"])

def log_usage():
    init_csv()
    old_stats = psutil.net_io_counters()
    while True:
        time.sleep(LOG_INTERVAL)
        new_stats = psutil.net_io_counters()
        upload = (new_stats.bytes_sent - old_stats.bytes_sent) / (1024 * 1024)
        download = (new_stats.bytes_recv - old_stats.bytes_recv) / (1024 * 1024)
        old_stats = new_stats

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(LOG_FILE, mode="a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, round(upload, 2), round(download, 2)])
        print(f"[{timestamp}] Upload: {upload:.2f} MB | Download: {download:.2f} MB")

if __name__ == "__main__":
    log_usage()
