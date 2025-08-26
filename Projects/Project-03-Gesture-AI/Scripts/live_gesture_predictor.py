import cv2
import mediapipe as mp
import joblib

model = joblib.load('../models/gesture_model.pkl')

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:
    
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame from camera.")
        continue

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)
            features = []
            for lm in handLms.landmark:
                features += [lm.x, lm.y, lm.z]
            prediction = model.predict([features])[0]
            cv2.putText(frame, f"Gesture: {prediction}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    cv2.imshow("Live Gesture Prediction", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
