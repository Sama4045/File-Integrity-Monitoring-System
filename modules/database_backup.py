"""
Database module for the File Integrity Monitoring project.

This module is responsible for:
- Creating the SQLite database
- Creating the events table
- Inserting events
- Retrieving events
"""

import sqlite3

from config import DATABASE_PATH


class Database:
    """
    Handles all database operations.
    """

    def __init__(self):
        """
        Constructor.
        Connect to the database and create the table if it does not exist.
        """
        self.connection = sqlite3.connect(
    DATABASE_PATH,
    check_same_thread=False
)
        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):
        """
        Create the events table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            event_type TEXT NOT NULL,
            file_path TEXT NOT NULL,
            hash_value TEXT
        )
        """

        self.cursor.execute(query)
        self.connection.commit()

    def insert_event(self, timestamp, event_type, file_path, hash_value):
        """
        Insert a monitoring event.
        """

        query = """
        INSERT INTO events
        (
            timestamp,
            event_type,
            file_path,
            hash_value
        )
        VALUES (?, ?, ?, ?)
        """

        self.cursor.execute(
            query,
            (
                timestamp,
                event_type,
                file_path,
                hash_value
            )
        )

        self.connection.commit()

    def get_all_events(self):
        """
        Return all events.
        """

        query = """
        SELECT *
        FROM events
        ORDER BY id DESC
        """

        self.cursor.execute(query)

        return self.cursor.fetchall()

    """
Database module for the File Integrity Monitoring project.

This module is responsible for:
- Creating the SQLite database
- Creating the events table
- Inserting events
- Retrieving events
"""

import sqlite3

from config import DATABASE_PATH


class Database:
    """
    Handles all database operations.
    """

    def __init__(self):
        """
        Constructor.
        Connect to the database and create the table if it does not exist.
        """
        self.connection = sqlite3.connect(DATABASE_PATH)
        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):
        """
        Create the events table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            event_type TEXT NOT NULL,
            file_path TEXT NOT NULL,
            hash_value TEXT
        )
        """

        self.cursor.execute(query)
        self.connection.commit()

    def insert_event(self, timestamp, event_type, file_path, hash_value):
        """
        Insert a monitoring event.
        """

        query = """
        INSERT INTO events
        (
            timestamp,
            event_type,
            file_path,
            hash_value
        )
        VALUES (?, ?, ?, ?)
        """

        self.cursor.execute(
            query,
            (
                timestamp,
                event_type,
                file_path,
                hash_value
            )
        )

        self.connection.commit()

    def get_all_events(self):
        """
        Return all events.
        """

        query = """
        SELECT *
        FROM events
        ORDER BY id DESC
        """

        self.cursor.execute(query)

        return self.cursor.fetchall()

    """
Database module for the File Integrity Monitoring project.

This module is responsible for:
- Creating the SQLite database
- Creating the events table
- Inserting events
- Retrieving events
"""

import sqlite3

from config import DATABASE_PATH


class Database:
    """
    Handles all database operations.
    """

    def __init__(self):
        """
        Constructor.
        Connect to the database and create the table if it does not exist.
        """
        self.connection = sqlite3.connect(DATABASE_PATH)
        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):
        """
        Create the events table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            event_type TEXT NOT NULL,
            file_path TEXT NOT NULL,
            hash_value TEXT
        )
        """

        self.cursor.execute(query)
        self.connection.commit()

    def insert_event(self, timestamp, event_type, file_path, hash_value):
        """
        Insert a monitoring event.
        """

        query = """
        INSERT INTO events
        (
            timestamp,
            event_type,
            file_path,
            hash_value
        )
        VALUES (?, ?, ?, ?)
        """

        self.cursor.execute(
            query,
            (
                timestamp,
                event_type,
                file_path,
                hash_value
            )
        )

        self.connection.commit()

    def get_all_events(self):
        """
        Return all events.
        """

        query = """
        SELECT *
        FROM events
        ORDER BY id DESC
        """

        self.cursor.execute(query)

        return self.cursor.fetchall()

    def get_total_events(self):
        """
        Return the total number of events.
        """

        query = """
        SELECT COUNT(*)
        FROM events
        """

        self.cursor.execute(query)

        return self.cursor.fetchone()[0]

    def close(self):
        """
        Close the database connection.
        """

        self.connection.close()
