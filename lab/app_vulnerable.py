"""Aplicação didática com SQL Injection intencional.

Execute somente em localhost, com os dados fictícios do laboratório.
Não exponha este serviço à rede.
"""

from pathlib import Path
import sqlite3

from flask import Flask, jsonify, request

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "lab_vulnerable.db"

app = Flask(__name__)


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            INSERT OR IGNORE INTO users (username, password)
            VALUES (?, ?)
            """,
            ("alice", "laboratorio123"),
        )


@app.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    username = str(data.get("username", ""))
    password = str(data.get("password", ""))

    # VULNERÁVEL: os valores recebidos são concatenados na instrução SQL.
    query = (
        "SELECT id, username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )

    with sqlite3.connect(DB_PATH) as conn:
        row = conn.execute(query).fetchone()

    if row:
        return jsonify({"authenticated": True, "user": row[1]})

    return jsonify({"authenticated": False, "message": "Credenciais inválidas"}), 401


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5001, debug=False)
