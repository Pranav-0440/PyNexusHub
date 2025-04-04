# Gesture AI Project ✋🤖

An AI-powered gesture recognition system using MediaPipe + OpenCV + scikit-learn. Control apps or games with custom hand gestures!

## 📁 Project Structure
- `scripts/`: Data collection + inference
- `data/`: Collected landmarks
- `models/`: Trained ML model
- `notebooks/`: Jupyter for training

## 🛠️ Setup
```bash
pip install -r requirements.txt
```

## 🧪 Usage
### 1. Collect Data
```bash
python scripts/gesture_data_collector.py
```
Press keys `1`, `2`, `3` to assign labels → `q` to stop.

### 2. Train Model
Open and run `notebooks/train_gesture_model.ipynb`

### 3. Run Real-Time Prediction
```bash
python scripts/live_gesture_predictor.py
```

---
Made with ❤️ by PG
