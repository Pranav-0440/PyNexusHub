# face_recognition/checkin_order.py

import guest_face_system
import cv2
import os
import sqlite3
from datetime import datetime
from order_tracking.track_order import track_order

DB_PATH = os.path.join("database", "guests.db")
KNOWN_FACES_DIR = os.path.join("assets", "guest_faces")

def load_known_faces():
    known_encodings = []
    known_names = []

    for name in os.listdir(KNOWN_FACES_DIR):
        for filename in os.listdir(os.path.join(KNOWN_FACES_DIR, name)):
            image_path = os.path.join(KNOWN_FACES_DIR, name, filename)
            image = guest_face_system.load_image_file(image_path)
            encoding = guest_face_system.face_encodings(image)[0]
            known_encodings.append(encoding)
            known_names.append(name)

    return known_encodings, known_names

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
    known_encodings, known_names = load_known_faces()
    video = cv2.VideoCapture(0)

    print("Scanning...")

    while True:
        ret, frame = video.read()
        if not ret:
            break

        rgb = frame[:, :, ::-1]
        faces = guest_face_system.face_locations(rgb)
        encodings = guest_face_system.face_encodings(rgb, faces)

        for encoding in encodings:
            matches = guest_face_system.compare_faces(known_encodings, encoding)
            if True in matches:
                match_index = matches.index(True)
                name = known_names[match_index]
                print(f"Welcome back, {name}!")

                update_guest_visit(name)
                guest_id = get_guest_id(name)
                if guest_id:
                    track_order(guest_id)
                else:
                    print("Guest ID not found in database.")
                video.release()
                cv2.destroyAllWindows()
                return

        cv2.imshow("Check-in Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video.release()
    cv2.destroyAllWindows()
    print("Face not recognized.")
