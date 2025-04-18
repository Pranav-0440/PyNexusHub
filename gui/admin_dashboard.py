import sqlite3
import csv
import os

DB_PATH = os.path.join("database", "guests.db")
ORDER_CSV = os.path.join("order_tracking", "orders.csv")

def show_all_guests():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM guests")
    rows = cursor.fetchall()
    conn.close()
    
    print("\n--- Guest List ---")
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Visits: {row[2]}, Last Visit: {row[3]}")

def show_order_history():
    print("\n--- Order History ---")
    try:
        with open(ORDER_CSV, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                print(f"Guest ID: {row[0]}, Order: {row[1]}, Amount: {row[2]}, Date: {row[3]}")
    except FileNotFoundError:
        print("No order history found.")

def search_guest():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    keyword = input("Enter Guest ID or Name: ")

    if keyword.isdigit():
        cursor.execute("SELECT * FROM guests WHERE id = ?", (int(keyword),))
    else:
        cursor.execute("SELECT * FROM guests WHERE name LIKE ?", ('%' + keyword + '%',))

    result = cursor.fetchall()
    if result:
        for row in result:
            print(f"\nID: {row[0]}, Name: {row[1]}, Visits: {row[2]}, Last Visit: {row[3]}")
    else:
        print("No matching guest found.")
    conn.close()

def update_guest():
    guest_id = input("Enter the ID of the guest to update: ")
    new_name = input("Enter new name: ")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE guests SET name = ? WHERE id = ?", (new_name, guest_id))
    conn.commit()
    conn.close()
    print("Guest updated successfully.")

def delete_guest():
    guest_id = input("Enter the ID of the guest to delete: ")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM guests WHERE id = ?", (guest_id,))
    conn.commit()
    conn.close()
    print("Guest deleted successfully.")

def main():
    while True:
        print("\n=== Admin Dashboard ===")
        print("1. View Guests")
        print("2. View Order History")
        print("3. Search Guest")
        print("4. Update Guest")
        print("5. Delete Guest")
        print("0. Exit")

        choice = input("Enter choice: ")
        if choice == '1':
            show_all_guests()
        elif choice == '2':
            show_order_history()
        elif choice == '3':
            search_guest()
        elif choice == '4':
            update_guest()
        elif choice == '5':
            delete_guest()
        elif choice == '0':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
