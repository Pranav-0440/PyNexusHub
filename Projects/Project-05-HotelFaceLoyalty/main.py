# main.py

import os
import sys

# Add paths for local module imports
sys.path.append(os.path.join(os.path.dirname(__file__), "guest_face_system"))
sys.path.append(os.path.join(os.path.dirname(__file__), "order_tracking"))
sys.path.append(os.path.join(os.path.dirname(__file__), "gui"))
sys.path.append(os.path.join(os.path.dirname(__file__), "database"))

from guest_face_system.register_face import register_new_guest
from guest_face_system.checkin_order import checkin_and_order
from gui.admin_dashboard import launch_dashboard
from database.setup_db import setup_database

def main():
    setup_database()  # Initialize the database and tables

    while True:
        print("\n=== HotelFaceLoyalty System ===")
        print("1. Register New Guest")
        print("2. Guest Check-in & Order")
        print("3. Launch Admin Dashboard")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            register_new_guest()
        elif choice == "2":
            checkin_and_order()
        elif choice == "3":
            launch_dashboard()
        elif choice == "4":
            print("👋 Exiting HotelFaceLoyalty System. Goodbye!")
            break
        else:
            print("❌ Invalid option. Please choose a valid number.")

if __name__ == "__main__":
    main()
