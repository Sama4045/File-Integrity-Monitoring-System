"""
Stable Monitoring module for File Integrity Monitoring system.
"""

import os
from datetime import datetime

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from modules.database import Database
from modules.hashing import calculate_hash


class MonitorHandler(FileSystemEventHandler):
    """
    Handles filesystem events safely and prevents spam duplicates.
    """

    def __init__(self, callback=None):
        super().__init__()

        self.database = Database()
        self.callback = callback

        # Prevent duplicate event spam
        self.last_event = None
        self.last_time = None

    # ===================================================
    # CORE EVENT PROCESSOR
    # ===================================================
    def log_event(self, event_type, file_path):

        if os.path.isdir(file_path):
            return

        # Timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Hash handling
        if event_type == "Deleted":
            hash_value = None
        else:
            try:
                hash_value = calculate_hash(file_path)
            except Exception:
                # File may be locked or removed
                return

        current_event = (event_type, file_path)

        # ===================================================
        # DUPLICATE FILTER (IMPROVED)
        # ===================================================
        if current_event == self.last_event:
            return

        self.last_event = current_event

        # Save to DB
        self.database.insert_event(
            timestamp,
            event_type,
            file_path,
            hash_value
        )

        # Callback to GUI
        if self.callback:
            self.callback(
                timestamp,
                event_type,
                file_path,
                hash_value
            )

    # ===================================================
    # EVENT HOOKS
    # ===================================================
    def on_created(self, event):
        self.log_event("Created", event.src_path)

    def on_modified(self, event):
        self.log_event("Modified", event.src_path)

    def on_deleted(self, event):
        self.log_event("Deleted", event.src_path)


class FolderMonitor:
    """
    Controls start/stop of monitoring with safe shutdown.
    """

    def __init__(self, callback=None):
        self.observer = Observer()
        self.handler = MonitorHandler(callback)
        self.running = False
        self.folder_path = None

    # ===================================================
    # START MONITORING
    # ===================================================
    def start(self, folder_path):

        if self.running:
            return

        self.folder_path = folder_path

        self.observer = Observer()  # fresh observer

        self.observer.schedule(
            self.handler,
            folder_path,
            recursive=True
        )

        self.observer.start()
        self.running = True

        print(f"[FIM] Monitoring started: {folder_path}")

    # ===================================================
    # STOP MONITORING (SAFE FIX)
    # ===================================================
    def stop(self):

        if not self.running:
            return

        try:
            self.observer.stop()
            self.observer.join(timeout=2)

        except Exception as e:
            print("Stop error:", e)

        self.running = False
        self.folder_path = None

        print("[FIM] Monitoring stopped")
