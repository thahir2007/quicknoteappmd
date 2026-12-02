import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
DB_NAME = "notes.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Lets us access columns by name like a dictionary
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


# Serve the single-page frontend
@app.route("/")
def index():
    return render_template("index.html")


# GET all saved notes from the SQLite database
@app.route("/api/notes", methods=["GET"])
def get_notes():
    conn = get_db_connection()
    rows = conn.execute("SELECT id, content, created_at FROM notes ORDER BY id DESC").fetchall()
    conn.close()
    notes = [dict(row) for row in rows]
    return jsonify({"notes": notes}), 200


# POST a new note to the Python backend and save it in SQLite
@app.route("/api/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    content = data.get("content", "").strip()

    if not content:
        return jsonify({"error": "Note content cannot be empty."}), 400

    created_at = datetime.now().strftime("%d %b %Y, %I:%M %p")

    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO notes (content, created_at) VALUES (?, ?)",
        (content, created_at),
    )
    note_id = cursor.lastrowid
    conn.commit()
    conn.close()

    new_note = {
        "id": note_id,
        "content": content,
        "created_at": created_at,
    }
    return jsonify({"note": new_note}), 201


# DELETE a note by ID
@app.route("/api/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Note deleted"}), 200


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
