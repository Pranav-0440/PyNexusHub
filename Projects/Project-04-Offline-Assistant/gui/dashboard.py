import sqlite3
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import ttkbootstrap as tb
from ttkbootstrap.constants import *

# ---------- Ensure Table Exists & Optionally Seed Data ----------
def initialize_database():
    conn = sqlite3.connect("database/usage_logs.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usage (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            upload REAL NOT NULL,
            download REAL NOT NULL
        )
    ''')
    conn.commit()

    # OPTIONAL: Add sample data if table is empty
    cursor.execute("SELECT COUNT(*) FROM usage")
    if cursor.fetchone()[0] == 0:
        now = datetime.now()
        for i in range(10):
            ts = (now - timedelta(minutes=i * 10)).strftime("%Y-%m-%d %H:%M:%S")
            upload = round(0.5 + i * 0.3, 2)
            download = round(1.0 + i * 0.7, 2)
            cursor.execute("INSERT INTO usage (timestamp, upload, download) VALUES (?, ?, ?)",
                           (ts, upload, download))
        conn.commit()

    conn.close()

# ---------- Data Fetcher ----------
def fetch_data():
    conn = sqlite3.connect("database/usage_logs.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    print("Tables:", cursor.fetchall())  # Debug print

    try:
        cursor.execute("SELECT timestamp, upload, download FROM usage ORDER BY timestamp DESC LIMIT 10")
        data = cursor.fetchall()
    except sqlite3.OperationalError as e:
        print("DB Error:", e)
        data = []

    conn.close()
    return data[::-1]

# ---------- Graph Update ----------
def update_graph():
    data = fetch_data()
    ax.clear()

    if not data:
        print("⚠️ No data to plot.")
        ax.set_facecolor("#1e1e2f")
        ax.text(0.5, 0.5, "No Data Available", color="gray", fontsize=14, ha="center", va="center")
        canvas.draw()
        return

    timestamps = [datetime.strptime(row[0], "%Y-%m-%d %H:%M:%S").strftime("%H:%M") for row in data]
    uploads = [row[1] for row in data]
    downloads = [row[2] for row in data]

    ax.plot(timestamps, uploads, marker='o', label="Upload (MB)", color="#00ff99", linewidth=2)
    ax.plot(timestamps, downloads, marker='o', label="Download (MB)", color="#3399ff", linewidth=2)
    ax.set_facecolor("#1e1e2f")
    ax.set_title("Network Usage (Last 10 Logs)", color="white", fontsize=14, weight="bold")
    ax.set_xlabel("Time", color="white")
    ax.set_ylabel("MB", color="white")
    ax.legend(facecolor="#2e2e3f", edgecolor="white")
    ax.grid(color="#444444", linestyle="--")

    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_color("white")

    canvas.draw()

# ---------- UI Setup ----------
initialize_database()

root = tb.Window(themename="darkly")
root.title("🌐 PGX Network Dashboard")
root.geometry("860x580")
root.resizable(False, False)

# Frame for Chart
frame = tb.Frame(root, bootstyle="dark", padding=10)
frame.pack(padx=20, pady=20, fill=BOTH, expand=True)

# Matplotlib config
fig, ax = plt.subplots(figsize=(7, 4), dpi=100)
fig.patch.set_facecolor("#1e1e2f")
canvas = FigureCanvasTkAgg(fig, master=frame)
canvas_widget = canvas.get_tk_widget()
canvas_widget.pack(fill="both", expand=True)
canvas_widget.configure(highlightthickness=0, bg="#1e1e2f")

# Refresh Button
refresh_button = tb.Button(
    root,
    text="🔁 Refresh Data",
    bootstyle="info-outline",
    command=update_graph,
    width=20
)
refresh_button.pack(pady=(0, 20))

# Initial Data Load
root.after(100, update_graph)
root.mainloop()
