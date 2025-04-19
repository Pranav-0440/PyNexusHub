import cv2
import os
import sqlite3

DB_PATH = os.path.join("database", "guests.db")
FACE_DIR = os.path.join("assets", "guest_faces")

def register_new_guest():
    name = input("Enter guest name: ").strip()

    # Validate name input
    if not name or len(name) < 2 or name.lower() in ["s", "q"]:
        print("❌ Invalid name. Please enter a valid full name.")
        return

    # Create guest_faces folder if it doesn't exist
    os.makedirs(FACE_DIR, exist_ok=True)
    guest_folder = os.path.join(FACE_DIR, name.replace(" ", "_"))
    os.makedirs(guest_folder, exist_ok=True)

    # Insert guest into database
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO guests (name, visits, last_visit) VALUES (?, ?, datetime('now'))",
        (name, 1)
    )
    guest_id = cursor.lastrowid
    conn.commit()
    conn.close()

    # Start webcam and capture one image
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Capturing image. Please stay still...")

    ret, frame = cap.read()
    if ret:
        img_name = f"{name.replace(' ', '_')}_{guest_id}.jpg"
        img_path = os.path.join(guest_folder, img_name)
        cv2.imwrite(img_path, frame)
        print(f"✅ Image saved to: {img_path}")
    else:
        print("❌ Failed to capture image.")

    cap.release()
