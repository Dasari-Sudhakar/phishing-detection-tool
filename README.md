# 🔐 Phishing Detection Tool (Hybrid SOC Engine)

A **hybrid phishing detection system** that identifies malicious URLs using a combination of **rule-based analysis** and **machine learning**, inspired by real-world **Security Operations Center (SOC)** workflows.

This project focuses on **defensive cybersecurity**, helping detect phishing attempts before users fall victim to credential theft or fraud.

---

## 📌 Project Overview

Phishing is one of the most common cyberattack vectors. This tool analyzes URLs by extracting security-relevant features and applies:

- **Rule-based detection** (SOC-style logic)
- **Machine Learning classification** (Random Forest)
- **Hybrid decision-making** for higher reliability

The system outputs:
- Risk score
- Rule verdict
- ML prediction
- Final phishing decision

---

## 🧠 Architecture

User Input (URL)
↓
Feature Extraction
↓
Rule-Based Scoring
↓
ML Prediction
↓
Hybrid Correlation Engine
↓
Final Verdict (SAFE / SUSPICIOUS / PHISHING)

yaml
Copy code

This architecture mirrors how **SOC tools correlate alerts** instead of relying on a single detection method.

---

## ⚙️ Features

- 🔍 URL feature extraction (length, dots, HTTPS, IP usage, keywords)
- 📏 Rule-based phishing scoring
- 🤖 Machine Learning classification (Random Forest)
- 🧠 SOC-style hybrid decision engine
- 🌐 Real-time URL scanning
- 🖥️ Streamlit-based web UI

---

## 🛠️ Tech Stack

- **Programming Language:** Python  
- **Machine Learning:** Scikit-learn (Random Forest)  
- **Data Processing:** Pandas, NumPy  
- **UI:** Streamlit  
- **Security Concepts:** Phishing detection, SOC alerting, rule correlation  

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository

git clone https://github.com/<your-username>/phishing-detection-tool.git
cd phishing-detection-tool

2️⃣ Install Dependencies
pip install -r requirements.txt
(or manually install: pandas, numpy, scikit-learn, streamlit, joblib)

3️⃣ Train the ML Model
python model/train_model.py

4️⃣ Run the Streamlit App
streamlit run app.py

Open in browser:
http://localhost:8501
