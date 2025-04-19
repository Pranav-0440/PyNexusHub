# main.py

from gui.admin_dashboard import launch_dashboard
from guest_face_system.checkin_order import checkin_and_order
from guest_face_system.register_face import register_new_guest

def main():
    while True:
        print("\n=== HotelFaceLoyalty System ===")
        print("1. Admin Dashboard")
        print("2. Guest Check-in with Face & Place Order")
        print("3. Register New Guest")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            launch_dashboard()
        elif choice == '2':
            checkin_and_order()
        elif choice == '3':
            register_new_guest()
        elif choice == '0':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again!")

if __name__ == "__main__":
    main()
