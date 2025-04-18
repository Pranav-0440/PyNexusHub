from gui.dashboard import launch_dashboard

if __name__ == "__main__":
    print("=== HotelFaceLoyalty ===")
    print("1. Launch Dashboard")
    print("0. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        launch_dashboard()
    else:
        print("Exiting...")
