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

    temp_path = "temp_frame.jpg"

    while True:
        ret, frame = video.read()
        if not ret:
            print("❌ Failed to read frame from webcam.")
            break

        cv2.imshow("🔎 Check-in Camera", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            print("🛑 Quit requested.")
            break

        if key == ord('s'):
            print("📸 's' pressed: Capturing and processing frame...")

            cv2.imwrite(temp_path, frame)
            print("✅ Frame saved for recognition.")

            try:
                result = DeepFace.find(
                    img_path=temp_path,
                    db_path=KNOWN_FACES_DIR,
                    enforce_detection=False
                )

                print("🔍 DeepFace search complete.")
                if len(result) > 0:
                    print("🔍 Result DataFrame shape:", result[0].shape)

                if len(result) > 0 and not result[0].empty:
                    match_info = result[0].iloc[0]
                    identity_path = match_info["identity"]
                    name_folder = os.path.basename(os.path.dirname(identity_path)).replace("__", " ")
                    print(f"👋 Welcome back, {name_folder}!")

                    update_guest_visit(name_folder)
                    guest_id = get_guest_id(name_folder)

                    if guest_id:
                        print(f"🧾 Guest ID {guest_id} found. Launching order tracking...")
                        track_order(guest_id)
                    else:
                        print("⚠️ Guest ID not found in database.")

                    break
                else:
                    print("❌ No matching face found. Please try again.")

            except Exception as e:
                print("⚠️ DeepFace error:", e)

    video.release()
    cv2.destroyAllWindows()
    if os.path.exists(temp_path):
        os.remove(temp_path)
    print("📷 Session ended.")
