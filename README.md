# 🚀 Social Media Sentiment Analysis Dashboard

A complete **Machine Learning + NLP + Dashboard** project that analyzes social media comments and classifies them into:

* 😊 Positive
* 😡 Negative
* 😐 Neutral

This project demonstrates **end-to-end data science workflow** with a real-world business use case.

---

## 📌 Overview

Social media platforms generate massive amounts of user opinions every second.
Manually analyzing this data is inefficient.

This project solves that problem using:

* Natural Language Processing (NLP)
* Machine Learning
* Interactive Dashboard

👉 It helps businesses understand:

* Customer satisfaction
* Product feedback
* Brand reputation
* Public sentiment trends

---

## 🧠 Key Features

✔ Sentiment classification (Positive / Negative / Neutral)
✔ TF-IDF based feature extraction
✔ Logistic Regression ML model
✔ FastAPI backend
✔ React + Vite frontend dashboard
✔ Real-time predictions
✔ Batch comment analysis
✔ Charts (Pie + Bar) for insights
✔ CSV upload support
✔ API documentation (Swagger UI)

---

## 🏗️ Tech Stack

### 🔹 Backend

* Python
* FastAPI
* Scikit-learn
* Pandas / NumPy
* TF-IDF Vectorizer
* Logistic Regression

### 🔹 Frontend

* React (Vite)
* Recharts (Charts)
* Lucide Icons
* Modern CSS UI

---

## 📂 Project Structure

```text
Social-Media-Sentiment-Analysis/
│
├── backend/
│   ├── app/
│   │   ├── core/
│   │   ├── services/
│   │   ├── schemas/
│   │   └── main.py
│   ├── data/
│   ├── models/
│   ├── outputs/
│   ├── scripts/
│   ├── requirements.txt
│   └── README.md
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 🔹 1. Clone Repository

```bash
git clone https://github.com/your-username/social-media-sentiment-dashboard.git
cd social-media-sentiment-dashboard
```

---

## 🔧 Backend Setup

```bash
cd backend

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt
```

### ▶ Run Backend

```bash
uvicorn app.main:app --reload
```

Open API Docs:

```text
http://127.0.0.1:8000/docs
```

---

## 💻 Frontend Setup

```bash
cd frontend

npm install
npm run dev
```

Open:

```text
http://127.0.0.1:5173
```

---

## 🚀 How It Works

```text
Social Media Text
        ↓
Text Cleaning
        ↓
Preprocessing (NLP)
        ↓
TF-IDF Vectorization
        ↓
Machine Learning Model
        ↓
Sentiment Prediction
        ↓
Dashboard Visualization
```

---

## 📊 Features Explained

### 🔹 1. Single Prediction

* Enter one comment
* Get instant sentiment result

### 🔹 2. Batch Analysis

* Paste multiple comments
* Get:

  * Sentiment distribution
  * Charts
  * Detailed predictions

### 🔹 3. Dashboard Insights

* Pie chart → sentiment ratio
* Bar chart → count analysis
* Table → detailed results

---

## 📈 Sample Output

**Input:**

```
I love this product
Worst service ever
Delivery was okay
```

**Output:**

```
Positive
Negative
Neutral
```

---

## 🧪 API Endpoints

| Method | Endpoint         | Description       |
| ------ | ---------------- | ----------------- |
| GET    | `/health`        | Check API status  |
| POST   | `/train`         | Train ML model    |
| GET    | `/metrics`       | Model accuracy    |
| POST   | `/predict`       | Single prediction |
| POST   | `/predict-batch` | Batch prediction  |
| POST   | `/predict-csv`   | CSV analysis      |

---

## 🎯 Use Cases

Used by companies like:

* Amazon
* Netflix
* Swiggy
* Zomato

Applications:

* Product review analysis
* Customer feedback monitoring
* Marketing campaign analysis
* Social media trend tracking

---

## 📊 Model Details

* Algorithm: Logistic Regression
* Feature Extraction: TF-IDF
* Evaluation Metrics:

  * Accuracy
  * Precision
  * Recall
  * F1 Score
  * Confusion Matrix

---

## 🔮 Future Improvements

* BERT / Transformer models
* Real-time Twitter API integration
* Multilingual sentiment analysis
* Emotion detection (happy, angry, sad)
* Live streaming dashboard

---

## 👨‍💻 Author

**Varad Payghan**
B.Tech CSE 

---

## ⭐ Support

If you like this project:

⭐ Star this repository
🍴 Fork it
📢 Share it

---

## 📜 License

This project is for educational and portfolio purposes.
