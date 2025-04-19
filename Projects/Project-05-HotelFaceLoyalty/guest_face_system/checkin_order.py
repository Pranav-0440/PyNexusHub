# guest_face_system/checkin_order.py

import os
import cv2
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
    cursor.execute(
        "UPDATE guests SET visits = visits + 1, last_visit = ? WHERE name = ?",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), name)
    )
    conn.commit()
    conn.close()

def extract_name_from_path(path):
    folder = os.path.basename(os.path.dirname(path))
    return folder.replace("_", " ")

def checkin_and_order():
    cap = cv2.VideoCapture(0)
    print("🔍 Scanning for face. Press 'q' to cancel.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to read from camera.")
            break

        cv2.imshow("Check-in Camera", frame)

        # Save a temp image to compare
        temp_img_path = "temp.jpg"
        cv2.imwrite(temp_img_path, frame)

        try:
            result = DeepFace.find(
                img_path=temp_img_path,
                db_path=KNOWN_FACES_DIR,
                enforce_detection=True,
                detector_backend="opencv"  # or "mediapipe" or "retinaface"
            )

            if len(result[0]) > 0:
                matched_path = result[0].iloc[0]["identity"]
                guest_name = extract_name_from_path(matched_path)
                print(f"✅ Welcome back, {guest_name}!")

                update_guest_visit(guest_name)
                guest_id = get_guest_id(guest_name)
                if guest_id:
                    track_order(guest_id)
                else:
                    print("⚠️ Guest ID not found in database.")

                cap.release()
                cv2.destroyAllWindows()
                os.remove(temp_img_path)
                return

        except Exception as e:
            print("⚠️ Face not detected or comparison failed:", str(e))

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("👤 Face not recognized or cancelled.")
