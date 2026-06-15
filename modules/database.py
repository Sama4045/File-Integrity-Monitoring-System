"""
Thread-safe SQLite database for FIM project.
"""

import sqlite3
import threading
import os


class Database:
    """
    Handles SQLite operations safely in multithreaded environment.
    """

    def __init__(self):
        self.db_path = os.path.join("database", "fim.db")

        # Ensure database folder exists
        os.makedirs("database", exist_ok=True)

        self.create_table()

    # ===================================================
    # CREATE TABLE
    # ===================================================
    def create_table(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS file_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            event_type TEXT,
            severity TEXT,
            file_path TEXT,
            hash_value TEXT
        )
        """)

        conn.commit()
        conn.close()

    # ===================================================
    # INSERT EVENT (UPDATED)
    # ===================================================
    def insert_event(self, timestamp, event_type, file_path, hash_value):

        severity = self.get_severity(event_type)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO file_events (
            timestamp,
            event_type,
            severity,
            file_path,
            hash_value
        )
        VALUES (?, ?, ?, ?, ?)
        """, (
            timestamp,
            event_type,
            severity,
            file_path,
            hash_value
        ))

        conn.commit()
        conn.close()

    # ===================================================
    # SEVERITY LOGIC
    # ===================================================
    def get_severity(self, event_type):

        if event_type == "Created":
            return "INFO"
        elif event_type == "Modified":
            return "WARNING"
        elif event_type == "Deleted":
            return "CRITICAL"
        else:
            return "INFO"

    # ===================================================
    # FETCH ALL LOGS
    # ===================================================
    def fetch_all(self):

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM file_events
        ORDER BY id DESC
        """)

        rows = cursor.fetchall()
        conn.close()

        return rows

    # ===================================================
    # DELETE ALL LOGS (optional utility)
    # ===================================================
    def clear_logs(self):

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("DELETE FROM file_events")

        conn.commit()
        conn.close()
