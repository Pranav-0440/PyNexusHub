# gesture_mouse.py
import cv2
import mediapipe as mp
import pyautogui
import numpy as np

# Setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.7, max_num_hands=1)
screen_w, screen_h = pyautogui.size()

cap = cv2.VideoCapture(0)
prev_click = {"left": False, "right": False}
scroll_reference = None

def calculate_distance(lm1, lm2):
    return np.sqrt((lm1.x - lm2.x) ** 2 + (lm1.y - lm2.y) ** 2)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            index_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
            thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
            middle_tip = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
            wrist = hand_landmarks.landmark[mp_hands.HandLandmark.WRIST]

            # --- Mouse Movement ---
            cursor_x = int(index_tip.x * screen_w)
            cursor_y = int(index_tip.y * screen_h)
            pyautogui.moveTo(cursor_x, cursor_y, duration=0.01)

            # --- Left Click (Index + Thumb) ---
            if calculate_distance(index_tip, thumb_tip) < 0.03:
                if not prev_click["left"]:
                    pyautogui.click()
                    prev_click["left"] = True
            else:
                prev_click["left"] = False

            # --- Right Click (Middle + Thumb) ---
            if calculate_distance(middle_tip, thumb_tip) < 0.03:
                if not prev_click["right"]:
                    pyautogui.click(button='right')
                    prev_click["right"] = True
            else:
                prev_click["right"] = False

            # --- Scrolling (Wrist vertical movement) ---
            wrist_y = wrist.y
            if scroll_reference is None:
                scroll_reference = wrist_y

            diff = wrist_y - scroll_reference
            if abs(diff) > 0.05:
                pyautogui.scroll(int(-diff * 1000))  # Positive diff scrolls down
                scroll_reference = wrist_y

    cv2.imshow("Gesture Mouse Control", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
