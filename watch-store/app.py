import os
import sqlite3
from flask import Flask, render_template, request, jsonify

# Create the Flask web application
app = Flask(__name__)

# Where the SQLite database file will be saved (matches the Dockerfile ENV)
DB_PATH = os.environ.get("DB_PATH", "/data/bookings.db")

def init_db():
    # Make sure the folder (like /data) exists before creating the database
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    # Connect to (or create) the SQLite database and create the bookings table
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                email TEXT NOT NULL,
                watch_name TEXT NOT NULL
            )
        """)

# Home page route: sends templates/index.html to the browser
@app.route("/")
def home():
    return render_template("index.html")

# API route: receives JSON from the frontend form and saves a booking
@app.route("/api/book", methods=["POST"])
def book_watch():
    data = request.get_json() or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    watch = data.get("watch", "").strip()

    # Basic check so empty submissions are rejected
    if not name or not email or not watch:
        return jsonify({"error": "Please fill all fields"}), 400

    # Insert the booking row into SQLite
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO bookings (customer_name, email, watch_name) VALUES (?, ?, ?)",
            (name, email, watch),
        )
    return jsonify({"message": "Booking saved!"}), 201

# API route: returns all saved bookings as JSON (good for checking your demo)
@app.route("/api/bookings", methods=["GET"])
def get_bookings():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM bookings ORDER BY id DESC").fetchall()
    return jsonify([dict(row) for row in rows])

# Run table creation when the app starts
init_db()

# Local dev runner (Gunicorn runs app:app in Docker)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
