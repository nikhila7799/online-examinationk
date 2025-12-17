import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Drop old table to avoid column errors
cur.execute("DROP TABLE IF EXISTS questions")

# Create table
cur.execute("""
CREATE TABLE questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_answer TEXT NOT NULL
)
""")

# Insert questions
cur.executemany("""
INSERT INTO questions 
(question, option_a, option_b, option_c, option_d, correct_answer)
VALUES (?, ?, ?, ?, ?, ?)
""", [
    ("Python is a ?", "Programming Language", "Snake", "Car", "Game", "Programming Language"),
    ("HTML stands for ?", "Hyper Text Language", "Hyper Tool Language",
     "Hyper Text Markup Language", "Hyper Machine Language",
     "Hyper Text Markup Language"),
    ("Python is ?", "Compiled", "Interpreted", "Both", "None", "Interpreted")
])

conn.commit()
conn.close()

print("✅ Database created successfully:", DB_PATH)



