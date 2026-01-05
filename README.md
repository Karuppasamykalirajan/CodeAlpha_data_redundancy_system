# Data Redundancy Removal System (Cloud Computing)

## 📌 Project Overview
This project implements a lightweight Data Redundancy Removal System that identifies duplicate and false-positive data before storing it in a database.  
Only unique and verified data entries are appended, ensuring database accuracy and storage efficiency.

The system is designed to be cloud-ready while remaining lightweight enough to run on low-resource systems.

---

## 🎯 Objectives
- Identify redundant (duplicate) data
- Detect false positives using similarity checks
- Validate new data against existing records
- Prevent duplicate data from being stored
- Append only unique and verified data
- Improve database accuracy and efficiency

---

## 🏗️ System Architecture
1. Data Ingestion
2. Data Preprocessing
3. Hash-based Validation
4. Similarity Check (False Positive Detection)
5. Database Storage (SQLite)

---

## 🛠️ Technologies Used
- Python 3
- SQLite (Local Database)
- SHA-256 Hashing
- String Similarity Matching

---

## ⚙️ How It Works
1. User inputs data
2. Data is normalized
3. Hash is generated and checked
4. Similarity is calculated against existing data
5. Duplicate or false-positive data is rejected
6. Only unique data is stored

---

## ▶️ How to Run
```bash
python main.py
