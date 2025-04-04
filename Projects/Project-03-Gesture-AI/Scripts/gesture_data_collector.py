import cv2
import mediapipe as mp
import csv
import os

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

save_path = "../data/gesture_data.csv"
if not os.path.exists(save_path):
    with open(save_path, mode='w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['label'] + [f'{axis}{i}' for i in range(21) for axis in ('x', 'y', 'z')])

def save_landmarks(label, landmarks):
    with open(save_path, mode='a', newline='') as f:
        writer = csv.writer(f)
        row = [label]
        for lm in landmarks.landmark:
            row.extend([lm.x, lm.y, lm.z])
        writer.writerow(row)

cap = cv2.VideoCapture(0)
current_label = "none"

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)
            if current_label != "none":
                save_landmarks(current_label, handLms)

    cv2.putText(frame, f"Label: {current_label}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    cv2.imshow("Data Collector", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'): break
    elif key == ord('1'): current_label = "thumbs_up"
    elif key == ord('2'): current_label = "fist"
    elif key == ord('3'): current_label = "peace"
    elif key == ord('0'): current_label = "none"

cap.release()
cv2.destroyAllWindows()
