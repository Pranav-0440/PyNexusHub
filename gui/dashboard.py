import tkinter as tk
from tkinter import messagebox

def launch_dashboard():
    window = tk.Tk()
    window.title("HotelFaceLoyalty Dashboard")
    window.geometry("400x300")

    tk.Label(window, text="Welcome to HotelFaceLoyalty System", font=("Helvetica", 14)).pack(pady=20)

    def show_info():
        messagebox.showinfo("Info", "More features coming soon!")

    tk.Button(window, text="Check Guest Info", command=show_info).pack(pady=10)
    tk.Button(window, text="Close", command=window.destroy).pack(pady=10)

    window.mainloop()

if __name__ == "__main__":
    launch_dashboard()
