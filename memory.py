

import sqlite3
from datetime import datetime

DB_NAME = "recallops.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def recall_incidents(query):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT service, description, root_cause, resolution, outcome
        FROM incidents
        WHERE service LIKE ?
           OR description LIKE ?
           OR root_cause LIKE ?
           OR resolution LIKE ?
        ORDER BY id DESC
        LIMIT 5
    """, tuple([f"%{query}%"] * 4))

    rows = cursor.fetchall()
    conn.close()

    return [
        f"Service: {r[0]}\nIncident: {r[1]}\n"
        f"Root Cause: {r[2]}\nResolution: {r[3]}\nOutcome: {r[4]}"
        for r in rows
    ]


def reflect_on_incidents(query):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT service, root_cause, resolution, outcome
        FROM incidents
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        return "No previous incident patterns found."

    patterns = {}
    for service, cause, resolution, outcome in rows:
        patterns[cause] = patterns.get(cause, 0) + 1

    repeated = [
        f"{cause}: occurred {count} times"
        for cause, count in patterns.items()
        if count > 1
    ]

    if repeated:
        return "Repeated incident patterns:\n" + "\n".join(repeated)

    return "No repeated root causes found yet."


def save_incident(service, description, root_cause,
                  resolution, outcome):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO incidents
        (service, description, root_cause, resolution,
         outcome, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        service,
        description,
        root_cause,
        resolution,
        outcome,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service TEXT,
            description TEXT,
            root_cause TEXT,
            resolution TEXT,
            outcome TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


initialize_database()
