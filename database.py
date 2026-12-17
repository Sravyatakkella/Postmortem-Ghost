
import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "postmortem.db"


# 1. Initialize database
def init_db():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                service TEXT NOT NULL,
                severity TEXT NOT NULL,
                description TEXT,
                root_cause TEXT,
                failed_fixes TEXT,
                resolution TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                service TEXT,
                recommendation TEXT,
                rating TEXT,
                outcome TEXT,
                comments TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()


# 2. Save incident
def save_incident(title, service, severity,
                  description, root_cause,
                  failed_fixes, resolution):

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT INTO incidents (
                title, service, severity,
                description, root_cause,
                failed_fixes, resolution
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            title, service, severity,
            description, root_cause,
            failed_fixes, resolution
        ))

        conn.commit()


# 3. Retrieve all incidents
def get_incidents():

    with sqlite3.connect(DB_PATH) as conn:

        return pd.read_sql_query(
            "SELECT * FROM incidents ORDER BY id DESC",
            conn
        )


# 4. Save feedback
def save_feedback(service, recommendation,
                  rating, outcome, comments):

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT INTO feedback (
                service, recommendation,
                rating, outcome, comments
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            service, recommendation,
            rating, outcome, comments
        ))

        conn.commit()


# 5. Retrieve all feedback
def get_feedback():

    with sqlite3.connect(DB_PATH) as conn:

        return pd.read_sql_query(
            "SELECT * FROM feedback ORDER BY id DESC",
            conn
        )


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")
