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

    # Create guest folder
    os.makedirs(FACE_DIR, exist_ok=True)
    guest_folder = os.path.join(FACE_DIR, name.replace(" ", "_"))
    os.makedirs(guest_folder, exist_ok=True)

    # Insert guest into DB
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO guests (name, visits, last_visit) VALUES (?, ?, datetime('now'))",
        (name, 1)
    )
    guest_id = cursor.lastrowid
    conn.commit()
    conn.close()

    # Start webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("📸 Press 's' to save photo, 'q' to cancel.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to grab frame.")
            break

        cv2.imshow("Register Face", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            img_name = f"{name.replace(' ', '_')}_{guest_id}.jpg"
            img_path = os.path.join(guest_folder, img_name)
            cv2.imwrite(img_path, frame)
            print(f"✅ Image saved to: {img_path}")
            break
        elif key == ord('q'):
            print("❌ Registration canceled.")
            break

    cap.release()
    cv2.destroyAllWindows()
