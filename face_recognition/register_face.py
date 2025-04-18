# face_recognition/register_face.py

import face_recognition
import cv2
import os
import sqlite3

DB_PATH = os.path.join("database", "guests.db")
FACE_DIR = os.path.join("assets", "guest_faces")

def register_new_guest():
    name = input("Enter guest name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    # Connect to DB and insert guest
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO guests (name, visits, last_visit) VALUES (?, ?, datetime('now'))", (name, 1))
    guest_id = cursor.lastrowid
    conn.commit()
    conn.close()

    # Create folder to store guest face
    guest_dir = os.path.join(FACE_DIR, str(guest_id))
    os.makedirs(guest_dir, exist_ok=True)

    # Open webcam and capture face
    cap = cv2.VideoCapture(0)
    print("Capturing face. Press 's' to save, 'q' to quit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow("Register Face", frame)
        key = cv2.waitKey(1)
        if key == ord('s'):
            image_path = os.path.join(guest_dir, "face.jpg")
            cv2.imwrite(image_path, frame)
            print(f"Face saved at {image_path}")
            break
        elif key == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
