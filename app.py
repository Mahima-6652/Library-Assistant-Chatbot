
import os
import sqlite3
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

app = Flask(__name__)

DATABASE = "library.db"

def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    author TEXT,
                    description TEXT,
                    available INTEGER)''')
    conn.commit()
    conn.close()

def seed_data():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM books")
    if c.fetchone()[0] == 0:
        books = [
            ("Python Basics", "John Smith", "Beginner guide to Python programming", 1),
            ("Flask Web Development", "Miguel Grinberg", "Build web apps using Flask framework", 1),
            ("Deep Learning Intro", "Ian Goodfellow", "Neural networks and AI fundamentals", 0),
            ("Modern JavaScript", "David Brown", "Advanced JavaScript techniques", 1)
        ]
        c.executemany("INSERT INTO books (title, author, description, available) VALUES (?, ?, ?, ?)", books)
        conn.commit()
    conn.close()

def get_books():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT title, author, description, available FROM books")
    books = c.fetchall()
    conn.close()
    return books

def smart_search(query):
    books = get_books()
    descriptions = [b[2] for b in books]
    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform(descriptions + [query])
    similarity = cosine_similarity(tfidf[-1], tfidf[:-1])
    index = np.argmax(similarity)
    return books[index]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    message = request.json["message"]

    if "policy" in message.lower():
        return jsonify({"response": "Max 3 books | 14 days | $1/day late fine"})

    if "recommend" in message.lower() or "suggest" in message.lower():
        book = smart_search(message)
        return jsonify({"response": f"Recommended: {book[0]} by {book[1]}"})

    book = smart_search(message)
    status = "Available" if book[3] else "Not Available"
    return jsonify({"response": f"{book[0]} by {book[1]} - {status}"})

if __name__ == "__main__":
    init_db()
    seed_data()
    app.run(debug=True)
