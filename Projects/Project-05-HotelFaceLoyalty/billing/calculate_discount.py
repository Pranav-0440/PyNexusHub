import sqlite3
import csv
import os

def calculate_discount(guest_id):
    db_path = "database/guests.db"
    orders_file = "database/orders.csv"

    if not os.path.exists(db_path):
        print("Guest database not found.")
        return 0

    if not os.path.exists(orders_file):
        print("Orders file not found.")
        return 0

    # Connect to the database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM guests WHERE id = ?", (guest_id,))
    guest = cursor.fetchone()
    conn.close()

    if not guest:
        print("Guest not found.")
        return 0

    visit_count = guest[2]  # Assuming column 3 = visit_count
    print(f"[DEBUG] Visit count: {visit_count}")

    # Count total orders from orders.csv
    total_orders = 0
    with open(orders_file, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == guest_id:
                total_orders += 1

    print(f"[DEBUG] Total orders: {total_orders}")

    # Simple discount logic
    discount = 0
    if visit_count >= 5 and total_orders >= 3:
        discount = 20
    elif visit_count >= 3:
        discount = 10
    elif total_orders >= 3:
        discount = 5

    print(f"Guest {guest_id} is eligible for a {discount}% discount.")
    return discount

if __name__ == "__main__":
    guest_id = input("Enter Guest ID to calculate discount: ").strip()
    discount = calculate_discount(guest_id)
    print(f"Final Discount: {discount}%")
