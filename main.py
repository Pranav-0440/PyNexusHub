# main.py

from gui.admin_dashboard import launch_dashboard
from face_recognition.register_guest import register_guest

def main():
    while True:
        print("\n=== HotelFaceLoyalty ===")
        print("1. Launch Dashboard")
        print("2. Register New Guest")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            launch_dashboard()
        elif choice == "2":
            register_guest()
        elif choice == "0":
            print("Exiting HotelFaceLoyalty...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
