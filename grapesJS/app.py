from flask import Flask, render_template, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "123456",
    "database": "grapes_editor"
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/save", methods=["POST"])
def save():
    data = request.json

    html = data["html"]
    css = data["css"]

    os.makedirs("storage", exist_ok=True)

    with open("storage/page.html", "w", encoding="utf-8") as f:
        f.write(html)

    with open("storage/page.css", "w", encoding="utf-8") as f:
        f.write(css)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO pages(html_content, css_content)
        VALUES(%s,%s)
    """, (html, css))

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message": "Kaydedildi"})

@app.route("/load")
def load():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM pages
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if row:
        return jsonify({
            "html": row["html_content"],
            "css": row["css_content"]
        })

    return jsonify({
        "html": "",
        "css": ""
    })

if __name__ == "__main__":
    app.run(debug=True)