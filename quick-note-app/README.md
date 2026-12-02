# Quick Note Application

A single-page note-taking web application built with **Python (Flask)**, **SQLite**, and **HTML/CSS/Vanilla JS**. Users can write, save, view, and delete notes asynchronously without refreshing the page.

## Tech Stack
- **Backend:** Python, Flask
- **Database:** SQLite (`notes.db`, auto-created on startup)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (`fetch` API)

## How to Run Locally
1. Extract this folder and open a terminal inside `quick-note-app`.
2. Install Flask:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Python server:
   ```bash
   python app.py
   ```
4. Open your browser and visit `http://127.0.0.1:5000`.

## API Endpoints
- **`GET /api/notes`** — Fetches all saved notes from SQLite ordered newest first.
- **`POST /api/notes`** — Validates and inserts a new note into SQLite, returning the saved record (`201 Created`).
- **`DELETE /api/notes/<id>`** — Deletes a note by ID (`200 OK`).
