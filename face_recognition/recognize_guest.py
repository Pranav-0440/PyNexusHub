import cv2
import face_recognition
import os
import pickle
import sqlite3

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

                update_guest_log(guest_name)
                cam.release()
                cv2.destroyAllWindows()
                return

        cv2.imshow("Face Recognition - Press 'q' to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
    print("[INFO] No match found.")

def update_guest_log(name):
    conn = sqlite3.connect("database/guests.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM guests WHERE name=?", (name,))
    result = cursor.fetchone()

    if result:
        visits = result[2] + 1
        orders = result[3]
        cursor.execute("UPDATE guests SET visits=? WHERE name=?", (visits, name))
        print(f"[UPDATED] Visit #{visits}. Total Orders: {orders}")

        if visits >= 3 and orders >= 5:
            print("[🎉 OFFER] Eligible for loyalty discount!")

    else:
        cursor.execute("INSERT INTO guests (name) VALUES (?)", (name,))
        print("[NEW] First-time guest logged.")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    recognize_guest()
