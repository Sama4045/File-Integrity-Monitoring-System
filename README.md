# File Integrity Monitoring (FIM) System

## Overview
This project is a File Integrity Monitoring (FIM) system built using Python.  
It monitors files in real time and detects:

- File creation
- File modification
- File deletion

All events are stored in a SQLite database and displayed in a Tkinter GUI.

---

## Features
- Real-time monitoring using Watchdog
- SHA-256 file hashing
- SQLite database logging
- Tkinter GUI interface
- Recursive folder monitoring
- Export logs feature
- Duplicate event prevention

---

## Technologies Used
- Python
- Watchdog
- SQLite3
- Tkinter
- Hashlib (SHA-256)

---

## Project Structure
FIM_Project/
├── modules/
├── database/
├── logs/
├── exports/
├── main.py
├── config.py
├── requirements.txt
├── README.md

---

## How to Run

```bash
python main.py

##  Installation
git clone https://github.com/Sama4045/File-Integrity-Monitoring-System.git
cd File-Integrity-Monitoring-System
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

## Author
Sama4045
