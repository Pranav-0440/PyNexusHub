# main.py

import os
import sys

# Add paths if needed
sys.path.append(os.path.join(os.path.dirname(__file__), 'guest_face_system'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'order_tracking'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'gui'))

from guest_face_system.register_face import register_new_guest
from guest_face_system.checkin_order import checkin_and_order
from gui.admin_dashboard import launch_dashboard
from database.setup_database import setup_database

def main():
    setup_database()  # Ensure DB is ready at startup

    while True:
        print("\n=== HotelFaceLoyalty System ===")
        print("1. Admin Dashboard")
        print("2. Guest Check-in with Face & Place Order")
        print("3. Register New Guest")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            launch_dashboard()
        elif choice == "2":
            checkin_and_order()
        elif choice == "3":
            register_new_guest()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
