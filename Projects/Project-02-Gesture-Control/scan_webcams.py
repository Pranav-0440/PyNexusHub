import cv2
print("\U0001F50D Scanning for available webcams...")
for i in range(10):
    cap = cv2.VideoCapture(i)
    if cap.read()[0]:
        print(f"✅ Webcam found at index {i}")
    else:
        print(f"❌ No webcam at index {i}")
    cap.release()
