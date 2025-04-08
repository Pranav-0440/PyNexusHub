import tkinter as tk
from tkinter import ttk
import csv
import os
from datetime import datetime
from collections import defaultdict
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

CSV_FILE = "logs/usage.csv"

def read_usage_by_day():
    daily_data = defaultdict(lambda: {"upload": 0.0, "download": 0.0})

    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    date_str = row["Timestamp"].split(" ")[0]
                    daily_data[date_str]["upload"] += float(row["Upload (MB)"])
                    daily_data[date_str]["download"] += float(row["Download (MB)"])
                except:
                    continue
    return daily_data

def plot_graph(frame):
    data = read_usage_by_day()
    dates = list(data.keys())[-7:]  # Last 7 days
    uploads = [data[d]["upload"] for d in dates]
    downloads = [data[d]["download"] for d in dates]

    fig, ax = plt.subplots(figsize=(6, 3))
    ax.bar(dates, uploads, label="Upload", color="#00bfff")
    ax.bar(dates, downloads, bottom=uploads, label="Download", color="#ff6347")
    ax.set_ylabel("MB")
    ax.set_title("Data Usage (Last 7 Days)")
    ax.legend()
    ax.tick_params(axis='x', rotation=45)

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(pady=5)

def update_usage_labels():
    today = datetime.now().strftime("%Y-%m-%d")
    data = read_usage_by_day()
    upload = data[today]["upload"]
    download = data[today]["download"]
    upload_label.config(text=f"📤 Upload Today\n{upload:.2f} MB")
    download_label.config(text=f"📥 Download Today\n{download:.2f} MB")
    root.after(5000, update_usage_labels)

# --- UI Setup ---

root = tk.Tk()
root.title("📊 PGX Data Usage Dashboard")
root.geometry("700x500")
root.configure(bg="#1e1e1e")

style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background="#2e2e2e", foreground="white", font=("Segoe UI", 14), padding=15)
style.configure("Header.TLabel", background="#1e1e1e", foreground="#00ff99", font=("Segoe UI", 22, "bold"))

header = ttk.Label(root, text="PGX Offline Assistant", style="Header.TLabel")
header.pack(pady=10)

label_frame = ttk.Frame(root)
label_frame.pack(pady=10)

upload_label = ttk.Label(label_frame, text="📤 Upload Today\nLoading...", style="TLabel", anchor="center", justify="center")
upload_label.pack(side="left", expand=True, fill="both", padx=20)

download_label = ttk.Label(label_frame, text="📥 Download Today\nLoading...", style="TLabel", anchor="center", justify="center")
download_label.pack(side="right", expand=True, fill="both", padx=20)

graph_frame = tk.Frame(root, bg="#1e1e1e")
graph_frame.pack(pady=5)

plot_graph(graph_frame)
update_usage_labels()
root.mainloop()
