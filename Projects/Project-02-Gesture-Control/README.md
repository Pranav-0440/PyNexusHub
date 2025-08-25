# Gesture Control Project

This project uses hand gestures to control keyboard inputs via webcam using Python, OpenCV, and MediaPipe.

## Features:
- ✋ Hand detection and landmark tracking
- 🚗 Map gestures to game controls (e.g., accelerate, brake, boost)
- 🧠 Custom gestures via distance measurements

## Setup:

```bash
# Create environment
python -m venv gesture-env
source gesture-env/Scripts/activate  # for Windows Bash
pip install -r requirements.txt
```

## Run: 
```bash
python Gesture_control.py
```

## Controls:
- Thumb & Index Open: Accelerate (Right Arrow)
- Thumb & Index Close: Brake (Left Arrow)
- Middle Finger Raised: Nitro (Up Arrow)

## Quit:
Press `q` to quit
