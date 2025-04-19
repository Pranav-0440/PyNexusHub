import cv2
import os
import sqlite3
from datetime import datetime

DB_PATH = os.path.join("database", "guests.db")
FACES_DIR = os.path.join("assets", "guest_faces")

def create_guest_record(name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO guests (name, visits, last_visit) VALUES (?, ?, ?)",
                   (name, 1, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    guest_id = cursor.lastrowid
    conn.close()
    return guest_id

def register_guest():
    name = input("Enter guest name: ").strip()
    folder_name = name.replace(" ", "__")  # Use __ for folder name
    guest_dir = os.path.join(FACES_DIR, folder_name)
    os.makedirs(guest_dir, exist_ok=True)

    guest_id = create_guest_record(name)
    print("📸 Press 's' to save photo, 'q' to cancel.")

    cap = cv2.VideoCapture(0)
    count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to capture image.")
            break

        cv2.imshow("Register Guest", frame)
        key = cv2.waitKey(1)

        if key & 0xFF == ord('s'):
            img_path = os.path.join(guest_dir, f"{folder_name}_{count}.jpg")
            cv2.imwrite(img_path, frame)
            print(f"✅ Image saved to: {img_path}")
            count += 1
            if count >= 5:  # Collect 5 images max
                break

        elif key & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("✅ Guest registration complete.")
