import tkinter as tk
from tkinter import messagebox
import sqlite3
import csv
import os

DB_PATH = os.path.join("database", "guests.db")
ORDER_CSV = os.path.join("order_tracking", "orders.csv")

def show_info():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM guests")
    rows = cursor.fetchall()
    conn.close()

    info = "\n--- Guest List ---\n"
    for row in rows:
        info += f"ID: {row[0]}, Name: {row[1]}, Visits: {row[2]}, Last Visit: {row[3]}\n"
    messagebox.showinfo("Guest Info", info)

def launch_dashboard():
    window = tk.Tk()
    window.title("HotelFaceLoyalty Dashboard")
    window.geometry("400x300")

    label = tk.Label(window, text="Welcome to HotelFaceLoyalty System", font=("Helvetica", 14))
    label.pack(pady=20)

    check_button = tk.Button(window, text="Check Guest Info", command=show_info)
    check_button.pack(pady=10)

    close_button = tk.Button(window, text="Close", command=window.destroy)
    close_button.pack(pady=10)

    window.mainloop()
