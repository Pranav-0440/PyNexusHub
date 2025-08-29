import subprocess
import tkinter as tk
from ttkbootstrap import Style
from ttkbootstrap.widgets import Label, Button, Frame
from ttkbootstrap.constants import *

# Store current running process
current_process = None

# ---------- Kill Previous Process ----------
def stop_current_process():
    global current_process
    if current_process and current_process.poll() is None:
        current_process.terminate()
        current_process = None
        status_label.config(text="🛑 No task running", bootstyle="danger")

# ---------- Launch Functions ----------
def launch_tracker():
    stop_current_process()
    start_process(["python", "tracker/net_logger.py"])
    status_label.config(text="📡 Network Tracker Running", bootstyle="info")

def launch_dashboard():
    stop_current_process()
    start_process(["python", "gui/dashboard.py"])
    status_label.config(text="📊 Dashboard Running", bootstyle="success")

def launch_chat():
    stop_current_process()
    start_process(["python", "assistant/chat.py"])
    status_label.config(text="🤖 Chat Assistant Running", bootstyle="warning")

def start_process(command):
    global current_process
    current_process = subprocess.Popen(command)

# ---------- GUI Setup ----------
style = Style("cyborg")  # Themes: darkly, superhero, morph, etc.
root = style.master
root.title("🌐 PGX Offline Assistant Launcher")
root.geometry("500x460")
root.resizable(False, False)

# ---------- Title Section ----------
header_frame = Frame(root, padding=20)
header_frame.pack(fill=X)

Label(
    header_frame,
    text="🚀 PGX Offline Assistant",
    font=("Segoe UI", 20, "bold"),
    bootstyle="primary"
).pack()

Label(
    header_frame,
    text="Select a module to launch",
    font=("Segoe UI", 12),
    bootstyle="secondary"
).pack()

# ---------- Status Indicator ----------
status_frame = Frame(root, padding=10)
status_frame.pack(fill=X)

status_label = Label(
    status_frame,
    text="🛑 No task running",
    font=("Segoe UI", 11, "bold"),
    bootstyle="danger"
)
status_label.pack(pady=10)

# ---------- Buttons Frame ----------
btn_frame = Frame(root, padding=20)
btn_frame.pack(fill=BOTH, expand=True)

Button(
    btn_frame,
    text="📡  Start Network Tracker",
    bootstyle="info-outline",
    width=30,
    command=launch_tracker
).pack(pady=10)

Button(
    btn_frame,
    text="📊  Open Dashboard",
    bootstyle="success-outline",
    width=30,
    command=launch_dashboard
).pack(pady=10)

Button(
    btn_frame,
    text="🤖  Open Chat Assistant",
    bootstyle="warning-outline",
    width=30,
    command=launch_chat
).pack(pady=10)

# ---------- Footer ----------
footer = Label(
    root,
    text="Made with ❤️ by PGX",
    font=("Segoe UI", 9),
    bootstyle="secondary"
)
footer.pack(pady=10)

# ---------- Exit Cleanup ----------
def on_closing():
    stop_current_process()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

# ---------- Run App ----------
root.mainloop()
