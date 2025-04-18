import cv2
import face_recognition
import os
import pickle
import sqlite3
from order_tracking.order_manager import create_order

DATA_DIR = "assets/guest_faces"

def load_known_faces():
    known_encodings = []
    known_names = []
    for file in os.listdir(DATA_DIR):
        if file.endswith(".pkl"):
            name = file[:-4]
            with open(os.path.join(DATA_DIR, file), "rb") as f:
                encoding = pickle.load(f)
                known_encodings.append(encoding)
                known_names.append(name)
    return known_encodings, known_names

def recognize_guest():
    known_encodings, known_names = load_known_faces()
    cam = cv2.VideoCapture(0)
    print("[INFO] Scanning for known faces...")

    while True:
        ret, frame = cam.read()
        if not ret:
            break

        rgb_frame = frame[:, :, ::-1]
        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        for encoding in face_encodings:
            matches = face_recognition.compare_faces(known_encodings, encoding)
            if True in matches:
                match_index = matches.index(True)
                guest_name = known_names[match_index]
                print(f"[MATCH] Welcome back, {guest_name}!")

                # Process the guest's order
                order_total = float(input(f"Enter the total amount for {guest_name}'s order: $"))
                create_order(guest_name, order_total)

                cam.release()
                cv2.destroyAllWindows()
                return

        cv2.imshow("Face Recognition - Press 'q' to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
    print("[INFO] No match found.")

if __name__ == "__main__":
    recognize_guest()
