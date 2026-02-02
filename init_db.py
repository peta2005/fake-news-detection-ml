import sqlite3
import os

DB_PATH = "database/app.db"

# Create database folder if not exists
os.makedirs("database", exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# ---------------------------
# Create users table
# ---------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL
)
""")

# ---------------------------
# Create predictions table
# ---------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    prediction TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

# ---------------------------
# Insert admin user (default)
# ---------------------------
cursor.execute("""
INSERT OR IGNORE INTO users (username, email, password, role)
VALUES ('admin', 'admin@system.com', 'admin123', 'admin')
""")

conn.commit()
conn.close()

print("Database initialized successfully!")
