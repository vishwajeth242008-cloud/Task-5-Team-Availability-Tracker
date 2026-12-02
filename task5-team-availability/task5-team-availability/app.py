import sqlite3
from pathlib import Path
from flask import Flask, redirect, render_template, url_for

app = Flask(__name__)
DB = Path(__file__).with_name("team.db")
MEMBERS = [("Alex Rivers", "Senior Developer", 1), ("Martha Chen", "UX Designer", 0), ("Jordan Taylor", "Project Manager", 1), ("Sofia Garcia", "Marketing Lead", 0)]

def connection():
    db = sqlite3.connect(DB); db.row_factory = sqlite3.Row; return db

def initialize():
    with connection() as db:
        db.execute("CREATE TABLE IF NOT EXISTS members (id INTEGER PRIMARY KEY, name TEXT, role TEXT, available INTEGER NOT NULL)")
        if not db.execute("SELECT 1 FROM members LIMIT 1").fetchone():
            db.executemany("INSERT INTO members (name, role, available) VALUES (?, ?, ?)", MEMBERS)

@app.get("/")
def index():
    with connection() as db: members = db.execute("SELECT * FROM members ORDER BY id").fetchall()
    return render_template("index.html", members=members)

@app.post("/toggle/<int:member_id>")
def toggle(member_id):
    with connection() as db:
        db.execute("UPDATE members SET available = CASE available WHEN 1 THEN 0 ELSE 1 END WHERE id = ?", (member_id,))
    return redirect(url_for("index"))

if __name__ == "__main__":
    initialize(); app.run(debug=True)
