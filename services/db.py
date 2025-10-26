import sqlite3
import json

DB_FILE = "candidates.db"


def create_tables():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            candidate_id TEXT PRIMARY KEY,
            data TEXT
        )
    """)
    conn.commit()
    conn.close()


def insert_candidate(data: dict):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO candidates (candidate_id, data) VALUES (?, ?)",
        (data["candidate_id"], json.dumps(data))
    )
    conn.commit()
    conn.close()


def get_all_candidates():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT data FROM candidates")
    rows = cursor.fetchall()
    conn.close()
    return [json.loads(r[0]) for r in rows]


def get_candidate_by_id(candidate_id: str):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT data FROM candidates WHERE candidate_id=?", (candidate_id,))
    row = cursor.fetchone()
    conn.close()
    return json.loads(row[0]) if row else None
