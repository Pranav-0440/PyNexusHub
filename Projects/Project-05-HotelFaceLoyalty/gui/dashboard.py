# gui/dashboard.py

import tkinter as tk
from tkinter import messagebox, simpledialog
import sqlite3

def fetch_guest_info(guest_id):
    conn = sqlite3.connect("database/guests.db")
    cursor = conn.cursor()
    cursor.execute("SELECT name, visits, total_orders FROM guests WHERE id = ?", (guest_id,))
    data = cursor.fetchone()
    conn.close()
    return data

def launch_dashboard():
    window = tk.Tk()
    window.title("HotelFaceLoyalty Dashboard")
    window.geometry("400x300")

    tk.Label(window, text="Welcome to HotelFaceLoyalty System", font=("Helvetica", 14)).pack(pady=20)

    def show_info():
        guest_id = simpledialog.askinteger("Input", "Enter Guest ID:")
        if guest_id:
            data = fetch_guest_info(guest_id)
            if data:
                name, visits, total_orders = data
                messagebox.showinfo("Guest Info",
                    f"Name: {name}\nVisits: {visits}\nOrders: {total_orders}")
            else:
                messagebox.showwarning("Not Found", "Guest ID not found.")

    tk.Button(window, text="Check Guest Info", command=show_info).pack(pady=10)
    tk.Button(window, text="Close", command=window.destroy).pack(pady=10)

    window.mainloop()
