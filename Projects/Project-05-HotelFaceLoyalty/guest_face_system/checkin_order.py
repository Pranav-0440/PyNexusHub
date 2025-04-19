# guest_face_system/checkin_order.py

import cv2
import os
import sqlite3
from datetime import datetime
from deepface import DeepFace
from order_tracking.track_order import track_order

DB_PATH = os.path.join("database", "guests.db")
KNOWN_FACES_DIR = os.path.join("assets", "guest_faces")

def get_guest_id(name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM guests WHERE name = ?", (name,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None

def update_guest_visit(name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE guests SET visits = visits + 1, last_visit = ? WHERE name = ?", 
                   (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), name))
    conn.commit()
    conn.close()

def capture_temp_image(filename="temp.jpg"):
    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("Cannot open camera.")
        return None

    print("Capturing image for check-in...")
    while True:
        ret, frame = cam.read()
        if not ret:
            print("Failed to grab frame.")
            break
        cv2.imshow("Check-in Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord('s'):
            cv2.imwrite(filename, frame)
            break

    cam.release()
    cv2.destroyAllWindows()
    return filename if os.path.exists(filename) else None

def checkin_and_order():
    temp_img_path = capture_temp_image()
    if not temp_img_path:
        print("Image capture failed.")
        return

    try:
        result = DeepFace.find(img_path=temp_img_path, db_path=KNOWN_FACES_DIR, enforce_detection=False)
        if result and not result[0].empty:
            guest_path = result[0].iloc[0]['identity']
            guest_name = os.path.basename(os.path.dirname(guest_path))  # Assuming folder name = guest name

            print(f"Welcome back, {guest_name}!")
            update_guest_visit(guest_name)
            guest_id = get_guest_id(guest_name)
            if guest_id:
                track_order(guest_id)
            else:
                print("Guest ID not found in database.")
        else:
            print("Face not recognized.")

    except Exception as e:
        print(f"Recognition failed: {e}")

    if os.path.exists(temp_img_path):
        os.remove(temp_img_path)
