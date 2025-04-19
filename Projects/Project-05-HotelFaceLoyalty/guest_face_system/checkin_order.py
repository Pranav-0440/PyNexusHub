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

def checkin_and_order():
    print("🔍 Starting face recognition...")

    video = cv2.VideoCapture(0)
    if not video.isOpened():
        print("❌ Could not access webcam.")
        return

    while True:
        ret, frame = video.read()
        if not ret:
            break

        # Save current frame temporarily for DeepFace to process
        temp_path = "temp_frame.jpg"
        cv2.imwrite(temp_path, frame)

        try:
            result = DeepFace.find(img_path=temp_path, db_path=KNOWN_FACES_DIR, enforce_detection=False)

            if len(result) > 0 and not result[0].empty:
                match_info = result[0].iloc[0]
                identity_path = match_info["identity"]
                
                # Folder name is like "Pranav__ghorpade", replace __ with space
                name_folder = os.path.basename(os.path.dirname(identity_path)).replace("__", " ")
                print(f"👋 Welcome back, {name_folder}!")

                update_guest_visit(name_folder)
                guest_id = get_guest_id(name_folder)

                if guest_id:
                    track_order(guest_id)
                else:
                    print("⚠️ Guest ID not found in database.")

                os.remove(temp_path)
                break

        except Exception as e:
            print("Recognition error:", e)

        cv2.imshow("🔎 Check-in Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video.release()
    cv2.destroyAllWindows()
    if os.path.exists(temp_path):
        os.remove(temp_path)
    print("📷 Session ended.")
