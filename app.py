from flask import Flask, jsonify, request
import psycopg2
import os

app = Flask(__name__)

def get_db():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        database=os.environ.get("DB_NAME", "psx"),
        user=os.environ.get("DB_USER", "postgres"),
        password=os.environ.get("DB_PASSWORD", "postgres")
    )

@app.route("/")
def home():
    return "PSX Watchlist API is running"

@app.route("/stocks", methods=["GET"])
def get_stocks():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, symbol, target_price FROM watchlist;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows)

@app.route("/stocks", methods=["POST"])
def add_stock():
    data = request.get_json()
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO watchlist (symbol, target_price) VALUES (%s, %s);",
        (data["symbol"], data["target_price"])
    )
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"status": "added"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
