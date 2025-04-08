# PGX Offline Assistant 🚀

**PGX = Personal Guardian eXperience**  
> A smart, privacy-first digital assistant designed to track data, assist offline, and elevate user productivity.

PGX Offline Assistant is a **privacy-first, offline platform** designed to track your internet data usage and provide AI-based assistance — all without needing any internet connection.

> Created with 💡 by PGX (Pranav Ghorpade)

---

## ✅ Core Features of PGX Offline Assistant

---

### 📊 Logs Total Internet Data Usage (Upload/Download)  
Tracks internet data usage using Python’s `psutil` module by:
- Monitoring uploaded and downloaded bytes.
- Logging data at regular intervals (e.g., every 5 minutes).
- Helps users understand consumption patterns, especially during mobile hotspot or tethered use.

---

### 💾 Stores Usage Data Locally in CSV (and SQLite soon)  
- Saves logs with timestamps in a `.csv` file for easy backup and analysis.  
- Future versions will include a **SQLite** database to allow smarter querying and persistent storage.

---

### 📈 Designed for Mobile Data and Hotspot Tracking  
- Tracks total network usage, regardless of whether it's from:
  - USB Tethering
  - Wi-Fi Hotspot
  - SIM-based modem devices (like JioFi)
- Perfect for monitoring mobile data consumption on PC.

---

### 🧠 Offline-Ready AI Assistant (Coming Soon)  
Planned feature to:
- Integrate a **local language model** (e.g., GPT4All, Mistral, LLaMA) using Python.
- Allow users to **chat, ask questions, and get help** from their personal assistant — with **zero internet dependency**.
- Extend capabilities to answer questions about usage history, generate summaries, and even assist with daily tasks.

> 🧠 *Why it matters:* Unlike cloud-based assistants, PGX Offline Assistant works entirely **offline**, offering **privacy and full control**.

---

### 🖼️ GUI Dashboard (Coming Soon)  
Planned feature to:
- Use `Tkinter`, `PyQt5`, or `Kivy` for a visual user interface.
- Display:
  - Daily / weekly / monthly data usage graphs
  - Usage summaries
  - Alerts when thresholds are crossed
- Fully interactive with user-friendly charts and buttons.

> 🧠 *Why it matters:* A GUI makes the assistant more accessible, especially for users who prefer visual tools over command-line interfaces.

---

### 🎤 Voice Support (Future Integration)  
Planned feature:
- Use offline voice recognition (like `Vosk`) to understand commands.
- Example commands:
  - “How much data have I used today?”
  - “Show me my usage history”
  - “Open assistant”
- Responses could be spoken via offline text-to-speech tools.

> 🧠 *Why it matters:* Adds a natural, assistant-like interaction — especially helpful for accessibility and hands-free operation.

---

## 🗂 Project Structure

```
PGX_Offline_Assistant/
├── main.py                # App launcher
├── tracker/
│   └── net_logger.py      # Tracks and logs internet usage
├── database/
│   └── usage_log.db       # (Planned) SQLite storage
├── assistant/
│   └── chat.py            # (Planned) Offline chatbot
├── gui/
│   └── dashboard.py       # (Planned) GUI for usage stats
└── logs/
    └── usage.csv          # CSV log of internet usage
```

---

## 🚀 Getting Started

1. **Clone the project:**
```bash
git clone https://github.com/yourusername/Offline_Assistant.git
cd PGX_Offline_Assistant
```

2. **Install required libraries:**
```bash
pip install psutil
```

3. **Run the usage logger:**
```bash
python tracker/net_logger.py
```

---

## 🧭 Roadmap

- [x] Data usage tracker in CLI
- [ ] SQLite database for efficient logging
- [ ] GUI dashboard with usage charts
- [ ] Offline chatbot integration
- [ ] Voice command support


