# face_recognition/register_guest.py

import os
import cv2
import face_recognition
import sqlite3

DB_PATH = os.path.join("database", "guests.db")
FACE_DIR = os.path.join("assets", "guest_faces")

os.makedirs(FACE_DIR, exist_ok=True)

def register_guest():
    name = input("Enter guest name: ")

    cam = cv2.VideoCapture(0)
    print("Capturing face. Press 's' to save the face.")
    while True:
        ret, frame = cam.read()
        if not ret:
            print("Failed to access camera")
            break
        cv2.imshow("Capture Face", frame)
        key = cv2.waitKey(1)
        if key == ord('s'):
            face_path = os.path.join(FACE_DIR, f"{name}.jpg")
            cv2.imwrite(face_path, frame)
            break

    cam.release()
    cv2.destroyAllWindows()

    # Add guest to database
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO guests (name, visits, last_visit) VALUES (?, ?, DATE('now'))", (name, 1))
    conn.commit()
    conn.close()
    print(f"{name} registered successfully.")
