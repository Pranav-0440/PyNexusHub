import tkinter as tk
from tkinter import ttk
import csv
import os
from datetime import datetime

CSV_FILE = "logs/usage.csv"

def read_usage_data():
    upload_total = 0.0
    download_total = 0.0
    today = datetime.now().strftime("%Y-%m-%d")

    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames and "Timestamp" in reader.fieldnames:
                for row in reader:
                    if today in row["Timestamp"]:
                        try:
                            upload_total += float(row["Upload (MB)"])
                            download_total += float(row["Download (MB)"])
                        except ValueError:
                            pass
            else:
                print("⚠️ CSV is missing header or invalid format.")
    else:
        print("⚠️ usage.csv not found.")
    return upload_total, download_total

def update_usage():
    upload, download = read_usage_data()
    upload_label.config(text=f"📤 Upload Today\n{upload:.2f} MB")
    download_label.config(text=f"📥 Download Today\n{download:.2f} MB")
    root.after(5000, update_usage)

# GUI Window
root = tk.Tk()
root.title("📊 PGX Data Usage Dashboard")
root.geometry("500x300")
root.configure(bg="#1e1e1e")

# Style
style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background="#2e2e2e", foreground="white", font=("Segoe UI", 16), padding=20)
style.configure("Header.TLabel", background="#1e1e1e", foreground="#00ff99", font=("Segoe UI", 22, "bold"), padding=10)

# Header
header = ttk.Label(root, text="PGX Offline Assistant", style="Header.TLabel")
header.pack(pady=(10, 5))

# Main Frame
frame = ttk.Frame(root, padding=10, style="TLabel")
frame.pack(expand=True, fill="both", padx=20, pady=10)

upload_label = ttk.Label(frame, text="📤 Upload Today\nLoading...", style="TLabel", anchor="center", justify="center")
upload_label.pack(side="left", expand=True, fill="both", padx=10)

download_label = ttk.Label(frame, text="📥 Download Today\nLoading...", style="TLabel", anchor="center", justify="center")
download_label.pack(side="right", expand=True, fill="both", padx=10)

update_usage()
root.mainloop()
