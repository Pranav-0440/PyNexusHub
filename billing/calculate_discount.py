import sqlite3
import csv
import os
from datetime import datetime

DB_PATH = os.path.join("database", "guests.db")
ORDER_CSV = os.path.join("order_tracking", "orders.csv")

def get_guest_info(guest_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM guests WHERE id = ?", (guest_id,))
    guest = cursor.fetchone()
    conn.close()
    return guest

def get_order_count(guest_id):
    count = 0
    if os.path.exists(ORDER_CSV):
        with open(ORDER_CSV, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == str(guest_id):
                    count += 1
    return count

def calculate_discount(guest_id):
    guest = get_guest_info(guest_id)
    if not guest:
        return "Guest not found."

    visit_count = guest[2]  # Assuming this is visit_count
    order_count = get_order_count(guest_id)

    # Discount logic
    if visit_count >= 5 and order_count >= 5:
        discount = 20
    elif visit_count >= 3 and order_count >= 3:
        discount = 15
    elif visit_count >= 2 and order_count >= 2:
        discount = 10
    else:
        discount = 5

    print(f"Guest: {guest[1]}, Visits: {visit_count}, Orders: {order_count}")
    print(f"Applicable Discount: {discount}%")
    return discount

if __name__ == "__main__":
    guest_id = input("Enter Guest ID to calculate discount: ")
    calculate_discount(guest_id)
