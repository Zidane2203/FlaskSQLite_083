import os
import sqlite3
from contextlib import closing

from flask import Flask, abort, flash, redirect, render_template, request, url_for

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "books.db")
MAKS_PANJANG = 100

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "praktikum-flask-sqlite")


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


def baca_form():
    judul = request.form.get("judul", "").strip()
    penulis = request.form.get("penulis", "").strip()
    if not judul or not penulis:
        return judul, penulis, "Judul dan penulis wajib diisi."
    if len(judul) > MAKS_PANJANG or len(penulis) > MAKS_PANJANG:
        return judul, penulis, f"Judul dan penulis maksimal {MAKS_PANJANG} karakter."
    return judul, penulis, None


def cari_buku(conn, id):
    return conn.execute("SELECT * FROM books WHERE id = ?", (id,)).fetchone()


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


@app.route("/add", methods=["GET", "POST"])
def add():
    judul = penulis = ""
    if request.method == "POST":
        judul, penulis, error = baca_form()
        if error:
            flash(error, "error")
        else:
            with closing(get_db()) as conn, conn:
                conn.execute("INSERT INTO books (judul, penulis) VALUES (?, ?)", (judul, penulis))
            flash("Buku berhasil ditambahkan.", "success")
            return redirect(url_for("index"))
    return render_template("add.html", judul=judul, penulis=penulis)


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    with closing(get_db()) as conn:
        book = cari_buku(conn, id)
    if book is None:
        abort(404)
    if request.method == "POST":
        judul, penulis, error = baca_form()
        if error:
            flash(error, "error")
            book = {"id": id, "judul": judul, "penulis": penulis}
        else:
            with closing(get_db()) as conn, conn:
                conn.execute(
                    "UPDATE books SET judul = ?, penulis = ? WHERE id = ?",
                    (judul, penulis, id),
                )
            flash("Data buku berhasil diperbarui.", "success")
            return redirect(url_for("index"))
    return render_template("edit.html", book=book)


@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    with closing(get_db()) as conn, conn:
        terhapus = conn.execute("DELETE FROM books WHERE id = ?", (id,)).rowcount
    if terhapus:
        flash("Buku berhasil dihapus.", "success")
    else:
        flash("Buku tidak ditemukan.", "error")
    return redirect(url_for("index"))


@app.errorhandler(404)
def tidak_ditemukan(_):
    return render_template("404.html"), 404


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=6001, debug=True)
