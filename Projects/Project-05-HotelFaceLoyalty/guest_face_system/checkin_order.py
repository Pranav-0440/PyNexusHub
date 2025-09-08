import cv2
import os
import sqlite3
from datetime import datetime
from deepface import DeepFace
from ..order_tracking.track_order import track_order


# --- Paths ---
DB_PATH = os.path.join("database", "guests.db")
KNOWN_FACES_DIR = os.path.join("assets", "guest_faces")

# --- Get Guest ID from DB ---
def get_guest_id(name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM guests WHERE name = ?", (name,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None

# --- Update visit details ---
def update_guest_visit(name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE guests SET visits = visits + 1, last_visit = ? WHERE name = ?",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), name)
    )
    conn.commit()
    conn.close()

# --- Main face recognition and check-in logic ---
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
            print("⚠️ Failed to capture frame.")
            break

        cv2.imshow("🔎 Check-in Camera", frame)
        key = cv2.waitKey(1) & 0xFF

        # Debug key press value
        if key != 255:
            print(f"[DEBUG] Key pressed: {key}")

        if key == ord('q'):
            print("❌ Quit requested.")
            break

        if key == ord('s'):
            print("📸 's' pressed: Processing frame for face recognition...")
            cv2.imwrite(temp_path, frame)

            try:
                result = DeepFace.find(
                    img_path=temp_path,
                    db_path=KNOWN_FACES_DIR,
                    enforce_detection=False
                )

                if len(result) > 0 and not result[0].empty:
                    match_info = result[0].iloc[0]
                    identity_path = match_info["identity"]
                    name_folder = os.path.basename(os.path.dirname(identity_path)).replace("__", " ")
                    print(f"👋 Welcome back, {name_folder}!")

                    update_guest_visit(name_folder)
                    guest_id = get_guest_id(name_folder)

                    if guest_id:
                        print(f"📦 Tracking order for Guest ID: {guest_id}")
                        track_order(guest_id)
                    else:
                        print("⚠️ Guest ID not found in database.")

                    break
                else:
                    print("❌ No match found. Try again or press 'q' to quit.")

            except Exception as e:
                print("Recognition error:", e)

    video.release()
    cv2.destroyAllWindows()

    if os.path.exists(temp_path):
        os.remove(temp_path)

    print("📷 Session ended.")
