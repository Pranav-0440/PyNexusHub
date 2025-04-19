# face_recognition/register_guest.py

import face_recognition
import cv2
import os
import sqlite3

def register_guest():
    name = input("Enter guest name: ")
    guest_id = input("Assign Guest ID: ")

    # Connect to DB
    conn = sqlite3.connect("database/guests.db")
    cursor = conn.cursor()

    # Save initial data
    cursor.execute("INSERT INTO guests (id, name, visits, total_orders) VALUES (?, ?, ?, ?)", 
                   (guest_id, name, 1, 0))
    conn.commit()
    conn.close()

    # Face capture
    cam = cv2.VideoCapture(0)
    print("Capturing face. Press 's' to save...")

    while True:
        ret, frame = cam.read()
        if not ret:
            break
        cv2.imshow("Register Face", frame)

        if cv2.waitKey(1) & 0xFF == ord('s'):
            path = f"assets/guest_faces/{guest_id}.jpg"
            cv2.imwrite(path, frame)
            print(f"Face saved to {path}")
            break

    cam.release()
    cv2.destroyAllWindows()
