from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

def get_questions():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM questions")
    questions = cur.fetchall()
    conn.close()
    return questions

# -------- LOGIN --------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        return redirect(url_for("exam"))
    return render_template("login.html")

# -------- EXAM --------
@app.route("/exam")
def exam():
    questions = get_questions()
    return render_template("exam.html", questions=questions)

# -------- SUBMIT --------
@app.route("/submit", methods=["POST"])
def submit():
    questions = get_questions()
    score = 0

    for q in questions:
        qid = str(q[0])           # question id
        correct = q[6]            # correct_answer
        user_ans = request.form.get(qid)

        if user_ans == correct:
            score += 1

    return render_template("result.html", score=score, total=len(questions))

if __name__ == "__main__":
    app.run(debug=True)

