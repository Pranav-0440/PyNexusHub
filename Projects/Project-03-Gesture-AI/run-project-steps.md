# 📌 How to Run Gesture AI Project

This guide explains how to set up, run, and test the Gesture AI Project.

---

## ✅ Step 1: Open the Project in VS Code

1. Launch **VS Code**.
2. Open the project folder:
   ```
   C:\Users\prana\ENGINEERING MATERIALS\PROJECTS\PyNexusHub\Projects\Project-03-Gesture-AI
   ```
3. Go to **Terminal → New Terminal**. This will open a terminal in your project directory.

---

## ✅ Step 2: Run the Gesture Data Collector

```bash
python Scripts/gesture_data_collector.py
```

🔹 This script will:
- Launch your webcam
- Detect hand landmarks using MediaPipe
- Save gesture data to:
  ```
  data/gesture_data.csv
  ```

💡 Make sure the `data/` folder exists. Create it if needed.

---

## ✅ Step 3: Train the Model

1. Open the notebook:
   ```
   notebooks/train_gesture_model.ipynb
   ```
2. Run the cells step-by-step (or click "Run All").

🔹 This will:
- Load data from `data/gesture_data.csv`
- Train a KNN model
- Save the trained model to:
  ```
  models/gesture_model.pkl
  ```

📦 Required packages:
```bash
pip install pandas scikit-learn joblib
```

---

## ✅ Step 4: Run the Live Gesture Predictor

```bash
python Scripts/live_gesture_predictor.py
```

🔹 This script will:
- Use your webcam to detect hand gestures
- Load the trained model
- Predict gestures in real time
- Trigger keyboard events using `pyautogui`

💡 Required packages:
```bash
pip install opencv-python mediapipe pyautogui numpy
```

---

## ✅ Helpful Terminal Commands

```bash
# Check current directory
pwd

# Navigate to project folder
cd "C:/Users/prana/ENGINEERING MATERIALS/PROJECTS/PyNexusHub/Projects/Project-03-Gesture-AI"
```

---

## ✅ Troubleshooting
- Make sure all folders (`data`, `models`, `notebooks`) exist.
- Check webcam permissions.
- Ensure required packages are installed.
- Run each step one at a time and check output.

---

Made with ❤️ by Pranav Ghorpade (PG)

