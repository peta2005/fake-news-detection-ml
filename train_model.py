import pandas as pd
import numpy as np
import re
import string
import pickle

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import json

import nltk
from nltk.corpus import stopwords

# Download stopwords (only first time)
nltk.download('stopwords')

print("Loading datasets...")

# ---------------------------
# STEP 1: Load datasets
# ---------------------------
fake_df = pd.read_csv("dataset/Fake.csv")
true_df = pd.read_csv("dataset/True.csv")

# ---------------------------
# STEP 2: Add labels
# ---------------------------
fake_df["label"] = 0   # Fake news
true_df["label"] = 1   # Real news

# ---------------------------
# STEP 3: Combine datasets
# ---------------------------
df = pd.concat([fake_df, true_df])
df = df.sample(frac=1).reset_index(drop=True)  # shuffle

print("Dataset loaded and combined")

# ---------------------------
# STEP 4: Text cleaning
# ---------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

df["text"] = df["text"].apply(clean_text)

# ---------------------------
# STEP 5: Features & labels
# ---------------------------
X = df["text"]
y = df["label"]

# ---------------------------
# STEP 6: Train-test split
# ---------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# ---------------------------
# STEP 7: TF-IDF Vectorization
# ---------------------------
vectorizer = TfidfVectorizer(
    stop_words=stopwords.words('english'),
    max_df=0.7
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# ---------------------------
# STEP 8: Train ML model
# ---------------------------
model = LogisticRegression()
model.fit(X_train_tfidf, y_train)

# ---------------------------
# STEP 9: Evaluate model
# ---------------------------
y_pred = model.predict(X_test_tfidf)
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy:.4f}")

# ---------------------------
# STEP 11: Confusion Matrix & Metrics
# ---------------------------
cm = confusion_matrix(y_test, y_pred)

report = classification_report(y_test, y_pred, output_dict=True)

metrics = {
    "accuracy": accuracy,
    "confusion_matrix": cm.tolist(),
    "precision": report["weighted avg"]["precision"],
    "recall": report["weighted avg"]["recall"],
    "f1_score": report["weighted avg"]["f1-score"]
}

# Save metrics for admin dashboard
with open("model/metrics.json", "w") as f:
    json.dump(metrics, f)

print("Model evaluation metrics saved!")

# ---------------------------
# STEP 10: Save model files
# ---------------------------
with open("model/model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("model/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("Model and vectorizer saved successfully!")
