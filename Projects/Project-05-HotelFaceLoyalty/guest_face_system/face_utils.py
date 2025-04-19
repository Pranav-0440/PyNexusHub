import cv2
from deepface import DeepFace
import os

def capture_live_image(save_path="live.jpg"):
    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("Cannot access the camera.")
        return False

    print("Capturing image. Press 's' to save, 'q' to quit.")
    while True:
        ret, frame = cam.read()
        if not ret:
            print("Failed to grab frame.")
            break
        cv2.imshow("Capture", frame)
        key = cv2.waitKey(1)

        if key == ord('s'):
            cv2.imwrite(save_path, frame)
            print(f"Image saved to {save_path}")
            break
        elif key == ord('q'):
            print("Image capture cancelled.")
            break

    cam.release()
    cv2.destroyAllWindows()
    return True

def recognize_guest(live_image_path="live.jpg", guest_db_path="guest_faces/"):
    if not os.path.exists(live_image_path):
        print("Live image not found!")
        return None

    result = DeepFace.find(img_path=live_image_path, db_path=guest_db_path, enforce_detection=False)
    if result and not result[0].empty:
        guest_path = result[0].iloc[0]['identity']
        guest_name = os.path.splitext(os.path.basename(guest_path))[0]
        return guest_name
    return None
