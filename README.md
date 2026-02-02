# 📰 Fake News Detection Using Machine Learning

## 📌 Project Overview
Fake news has become a major challenge in the digital era, spreading misinformation rapidly through online platforms.  
This project implements a **Machine Learning–based Fake News Detection System** integrated with a **web application** that allows users to verify the authenticity of news articles in real time.



The system uses **Natural Language Processing (NLP)** techniques and a **Logistic Regression** classifier trained on real-world datasets.  
It also includes an **Admin Dashboard** for monitoring system analytics and model performance.

---

## 🎯 Objectives
- To detect fake and real news articles using Machine Learning
- To provide a user-friendly web interface for news verification
- To store and analyze prediction history
- To provide an admin dashboard with analytics and evaluation metrics

---

## 🧠 Features

### 👤 User Features
- User registration and login
- Submit news text for prediction
- Instant classification as **Fake News** or **Real News**
- View personal prediction statistics
- Clean and modern user dashboard

### 👑 Admin Features
- Admin login (secured)
- View total users and predictions
- Fake vs Real news analytics
- Prediction trends over time
- Confusion matrix visualization
- Model performance metrics:
  - Accuracy
  - Precision
  - Recall
  - F1-score
- Clear prediction history (admin-only control)

---

## 🧪 Machine Learning Details

- **Dataset**:
  - `Fake.csv` – Fake news articles
  - `True.csv` – Real news articles

- **Preprocessing**:
  - Text cleaning
  - Stopword removal
  - Lowercasing and punctuation removal

- **Feature Extraction**:
  - TF-IDF Vectorization

- **Algorithm Used**:
  - Logistic Regression

- **Evaluation Metrics**:
  - Accuracy
  - Precision
  - Recall
  - F1-Score
  - Confusion Matrix

## Data Preprocessing (NLP)

Before training, the text data undergoes Natural Language Processing (NLP) steps to improve model accuracy:

Conversion to lowercase

Removal of:

URLs

HTML tags

Numbers

Punctuation

Stopword removal using NLTK

Text normalization

 ## We used TF-IDF (Term Frequency–Inverse Document Frequency) to convert text into numerical form.
---

## Combined Workflow of ML
Raw News Text
      ↓
Text Preprocessing (NLP)
      ↓
TF-IDF Vectorization
      ↓
Logistic Regression Model
      ↓
Fake / Real Prediction


## NLP Techniques Used in This Project

The following Natural Language Processing (NLP) steps are applied:

1️⃣ Lowercasing

All text is converted to lowercase to avoid treating words like “News” and “news” as different.

2️⃣ Removing URLs and HTML Tags

Links and HTML tags do not contribute to meaning and are removed.

3️⃣ Removing Punctuation and Numbers

Special characters and digits are removed to reduce noise.

4️⃣ Stopword Removal

Common words such as “the”, “is”, “and” are removed using NLTK stopwords, as they do not help in classification.

5️⃣ Text Normalization

The cleaned text is standardized so that the model focuses only on important words.


## TF-IDF Vectorization
What is TF-IDF?

TF-IDF (Term Frequency–Inverse Document Frequency) is a feature extraction technique used to convert text into numerical form.

Machine learning models cannot understand text, so TF-IDF converts words into numbers.

## Logistic Regression
What is Logistic Regression?

Logistic Regression is a supervised machine learning algorithm used for binary classification problems.

In this project, it classifies news as:

Fake News (0)

Real News (1)

## 🏗️ System Architecture

Dataset (Fake.csv, True.csv)
↓
Text Preprocessing (NLP)
↓
TF-IDF Vectorization
↓
ML Model Training
↓
Saved Model (model.pkl)
↓
Flask Web Application
↓
User Prediction & Admin Analytics


---

## 🛠️ Tools & Technologies

### Programming Languages
- Python
- HTML
- CSS
- JavaScript

### Frameworks & Libraries
- Flask
- Scikit-learn
- Pandas
- NumPy
- NLTK
- Bootstrap
- Chart.js

### Database
- SQLite

---

## 📂 Project Structure

Fake news detection/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── dataset/
│ ├── Fake.csv
│ └── True.csv
│
├── model/
│ ├── model.pkl
│ ├── vectorizer.pkl
│ └── metrics.json
│
├── database/
│ └── app.db
│
├── templates/
│ ├── login.html
│ ├── Register.html
│ ├── user_dashboard.html
│ ├── admin_dashboard.html
│ └── predict.html
│
└── static/
├── css/
│ └── style.css
└── js/
└── chart.js


---

## ▶️ How to Run the Project

### 1️⃣ Create Virtual Environment
```bash
python -m venv venv
2️⃣ Activate Virtual Environment
# Windows
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Train the Model
python train_model.py

5️⃣ Run the Application
python app.py

6️⃣ Open in Browser
http://127.0.0.1:5000

🔐 Admin Login (Default)
Email: admin@system.com
Password: admin123


📈 Future Enhancements
Support for multilingual news detection

Image and video-based fake news detection

Deep learning models (LSTM, BERT)

API integration for external platforms

📚 References
Scikit-learn Documentation

NLTK Documentation

Fake News Dataset (Kaggle)

Research papers on Fake News Detection



✅ Conclusion
This project demonstrates the effective use of Machine Learning and NLP to detect fake news in real time.
The integration of a web interface and admin analytics makes the system practical, scalable, and suitable for real-world applications.