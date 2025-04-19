# face_recognition/recognize_face.py

import os
import cv2
import guest_face_system
import sqlite3
from datetime import datetime

DB_PATH = os.path.join("database", "guests.db")
FACE_DIR = os.path.join("assets", "guest_faces")

def load_known_faces():
    known_encodings = []
    guest_names = []
    
    for filename in os.listdir(FACE_DIR):
        if filename.endswith(".jpg"):
            image_path = os.path.join(FACE_DIR, filename)
            image = guest_face_system.load_image_file(image_path)
            encoding = guest_face_system.face_encodings(image)[0]
            known_encodings.append(encoding)
            guest_names.append(os.path.splitext(filename)[0])
    
    return known_encodings, guest_names

def recognize_guest():
    known_encodings, guest_names = load_known_faces()

    cam = cv2.VideoCapture(0)
    print("Recognizing face. Press 'q' to quit.")

    while True:
        ret, frame = cam.read()
        if not ret:
            print("Failed to access camera")
            break

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        face_locations = guest_face_system.face_locations(rgb_frame)
        face_encodings = guest_face_system.face_encodings(rgb_frame, face_locations)

        for face_encoding in face_encodings:
            matches = guest_face_system.compare_faces(known_encodings, face_encoding)
            if True in matches:
                match_index = matches.index(True)
                name = guest_names[match_index]

                print(f"Welcome back, {name}!")
                update_guest_visit(name)
                cam.release()
                cv2.destroyAllWindows()
                return name  # Return name for further use

        cv2.imshow("Recognize Face", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
    return None

def update_guest_visit(name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE guests SET visits = visits + 1, last_visit = DATE('now') WHERE name = ?", (name,))
    conn.commit()
    conn.close()
    print(f"Visit count updated for {name}.")
