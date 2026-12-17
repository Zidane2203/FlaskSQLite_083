import os
import sqlite3
from contextlib import closing

from flask import Flask, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "books.db")

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn, conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                judul VARCHAR(100) NOT NULL,
                penulis VARCHAR(100) NOT NULL
            )
            """
        )


@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    with closing(get_db()) as conn:
        if q:
            pola = f"%{q}%"
            books = conn.execute(
                "SELECT * FROM books WHERE judul LIKE ? OR penulis LIKE ? ORDER BY id DESC",
                (pola, pola),
            ).fetchall()
        else:
            books = conn.execute("SELECT * FROM books ORDER BY id DESC").fetchall()
        total = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
    return render_template("index.html", books=books, q=q, total=total)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=6001, debug=True)
