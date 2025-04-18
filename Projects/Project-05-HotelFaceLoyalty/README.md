# 🏨 Smart Hotel Management System – Face Recognition & Loyalty Discount

A modern and intelligent Hotel Management System that uses **Facial Recognition** to identify guests, track their **visit and order history**, and offer **personalized loyalty discounts** based on engagement. Built to automate guest experiences and reward loyal customers without the need for cards, apps, or manual logins.

---

## 🌟 Key Features

### 🎭 Facial Recognition
- Uses computer vision to scan and recognize returning guests.
- Identifies guests in real-time as they enter the hotel.
- Stores facial data securely for future identification.

### 📇 Guest Visit & Order Tracking
- Maintains a database of guest profiles with:
  - Number of visits
  - Order history
  - Total amount spent

### 💸 Dynamic Loyalty Discount System
- Automatically applies discounts based on:
  - Frequency of visits
  - Total number of orders
- Example: `Discount = (Visits × 2%) + (Orders × 1%)` (max cap: 25%)

### 🛒 Smart Billing System
- Automatically adjusts the bill with discounts.
- Generates digital receipts and adds to guest history.

### 📈 Analytics Dashboard *(Coming Soon)*
- View most loyal guests.
- Analyze peak check-in times and order trends.
- Export customer loyalty reports.

### 🔐 Admin Features
- Admin login system with secure access.
- Manage guest records, orders, and facial data.
- Add/edit menu items and billing rates.

---

## 🧠 Why This is Unique

Unlike traditional systems, this project uses **face recognition** to automate guest identification and **reward loyalty dynamically** — no login, no QR codes, no fuss. It brings a futuristic, personalized hospitality experience to hotels and cafes.

---

## 🛠️ Tech Stack

### 💻 Desktop Version (C++ + OpenCV)
- OpenCV for face detection and recognition
- C++ for fast local processing
- SQLite or CSV for lightweight data storage

### 🌐 Web Version (Optional)
- Frontend: React.js
- Backend: Node.js or Python Flask
- Face Recognition: Python (OpenCV + face_recognition)
- Database: MongoDB or MySQL

---
