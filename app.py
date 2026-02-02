from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3
import pickle
import json
from datetime import datetime


app = Flask(__name__)
app.secret_key = "secret_key_123"

DB_PATH = "database/app.db"

# Load trained ML model
model = pickle.load(open("model/model.pkl", "rb"))
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))

# Load model metrics
with open("model/metrics.json", "r") as f:
    model_metrics = json.load(f)

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return redirect(url_for('login'))

# -------------------------
# LOGIN
# -------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        user = conn.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        ).fetchone()
        conn.close()

        if user:
            session['user_id'] = user['id']
            session['role'] = user['role']
            session['username'] = user['username']

            if user['role'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            else:
                return redirect(url_for('user_dashboard'))

        return "Invalid login credentials"

    return render_template('login.html')

# -------------------------
# REGISTER
# -------------------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO users (username, email, password, role) VALUES (?, ?, ?, ?)",
            (username, email, password, 'user')
        )
        conn.commit()
        conn.close()

        return redirect(url_for('login'))

    return render_template('Register.html')

# -------------------------
# USER DASHBOARD
# -------------------------
@app.route('/user_dashboard')
def user_dashboard():
    if 'user_id' not in session or session['role'] != 'user':
        return redirect(url_for('login'))

    conn = get_db_connection()

    total_predictions = conn.execute(
        "SELECT COUNT(*) FROM predictions WHERE user_id=?",
        (session['user_id'],)
    ).fetchone()[0]

    fake_count = conn.execute(
        "SELECT COUNT(*) FROM predictions WHERE user_id=? AND prediction='FAKE NEWS'",
        (session['user_id'],)
    ).fetchone()[0]

    real_count = conn.execute(
        "SELECT COUNT(*) FROM predictions WHERE user_id=? AND prediction='REAL NEWS'",
        (session['user_id'],)
    ).fetchone()[0]

    recent_predictions = conn.execute("""
        SELECT prediction, created_at
        FROM predictions
        WHERE user_id=?
        ORDER BY created_at DESC
        LIMIT 3
    """, (session['user_id'],)).fetchall()

    conn.close()

    return render_template(
        'user_dashboard.html',
        username=session['username'],
        total_predictions=total_predictions,
        fake_count=fake_count,
        real_count=real_count,
        recent_predictions=recent_predictions
    )
# -------------------------
# PREDICT FAKE / REAL
# -------------------------
@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if 'user_id' not in session or session['role'] != 'user':
        return redirect(url_for('login'))

    result = None
    confidence = None

    if request.method == 'POST':
        news_text = request.form['news']

        transformed_text = vectorizer.transform([news_text])
        prediction = model.predict(transformed_text)[0]

        prob = model.predict_proba(transformed_text)[0]
        confidence = round(max(prob) * 100, 2)

        result = "REAL NEWS" if prediction == 1 else "FAKE NEWS"

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO predictions (user_id, prediction) VALUES (?, ?)",
            (session['user_id'], result)
        )
        conn.commit()
        conn.close()

    return render_template("predict.html", result=result, confidence=confidence)

# -------------------------
# ADMIN DASHBOARD
# -------------------------
@app.route('/admin_dashboard')
def admin_dashboard():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))

    conn = get_db_connection()

    # Total users (excluding admin)
    total_users = conn.execute(
        "SELECT COUNT(*) FROM users WHERE role='user'"
    ).fetchone()[0]

    # Total predictions
    total_predictions = conn.execute(
        "SELECT COUNT(*) FROM predictions"
    ).fetchone()[0]

    # Fake vs Real count
    fake_count = conn.execute(
        "SELECT COUNT(*) FROM predictions WHERE prediction='FAKE NEWS'"
    ).fetchone()[0]

    real_count = conn.execute(
        "SELECT COUNT(*) FROM predictions WHERE prediction='REAL NEWS'"
    ).fetchone()[0]

    # Predictions over time (date-wise)
    rows = conn.execute("""
        SELECT DATE(created_at) as date, COUNT(*) as count
        FROM predictions
        GROUP BY DATE(created_at)
        ORDER BY DATE(created_at)
    """).fetchall()

    # Calculate percentages
    total = fake_count + real_count
    fake_percent = round((fake_count / total) * 100, 2) if total else 0
    real_percent = round((real_count / total) * 100, 2) if total else 0

    # Recent predictions
    recent_predictions = conn.execute("""
        SELECT users.username, predictions.prediction, predictions.created_at
        FROM predictions
        JOIN users ON predictions.user_id = users.id
        ORDER BY predictions.created_at DESC
        LIMIT 5
    """).fetchall()

    conn.close()

    dates = [row['date'] for row in rows]
    counts = [row['count'] for row in rows]

    # Model metrics
    confusion_matrix_data = model_metrics["confusion_matrix"]
    accuracy = round(model_metrics["accuracy"] * 100, 2)
    precision = round(model_metrics["precision"] * 100, 2)
    recall = round(model_metrics["recall"] * 100, 2)
    f1_score = round(model_metrics["f1_score"] * 100, 2)

    return render_template(
        'admin_dashboard.html',
        total_users=total_users,
        total_predictions=total_predictions,
        fake_count=fake_count,
        real_count=real_count,
        dates=dates,
        counts=counts,
        fake_percent=fake_percent,
        real_percent=real_percent,
        recent_predictions=recent_predictions,
        accuracy=accuracy,
        precision=precision,
        recall=recall,
        f1_score=f1_score,
        confusion_matrix_data=confusion_matrix_data
    )

# -------------------------
# LOGOUT
# -------------------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# -------------------------
# EXPORT PREDICTIONS
# -------------------------
@app.route('/export_predictions')
def export_predictions():
    if session.get('role') != 'admin':
        return redirect(url_for('login'))

    conn = get_db_connection()
    data = conn.execute("""
        SELECT users.username, predictions.prediction, predictions.created_at
        FROM predictions
        JOIN users ON predictions.user_id = users.id
    """).fetchall()
    conn.close()

    import csv
    from flask import Response

    def generate():
        yield 'username,prediction,date\n'
        for row in data:
            yield f"{row['username']},{row['prediction']},{row['created_at']}\n"

    return Response(generate(), mimetype='text/csv',
        headers={"Content-Disposition": "attachment;filename=predictions.csv"})

# -------------------------
# CLEAR PREDICTIONS
# -------------------------
@app.route('/clear_predictions')
def clear_predictions():
    if session.get('role') != 'admin':
        return redirect(url_for('login'))

    conn = get_db_connection()
    conn.execute("DELETE FROM predictions")
    conn.commit()
    conn.close()

    return redirect(url_for('admin_dashboard'))

if __name__ == "__main__":
    app.run(debug=True)
