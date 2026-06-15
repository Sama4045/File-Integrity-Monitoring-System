"""
GUI module for File Integrity Monitoring System (FIM)
"""

import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox

import csv
import os
from datetime import datetime

from modules.monitor import FolderMonitor


class FIMGUI:
    """
    Main GUI class for FIM system.
    """

    def __init__(self, root):
        self.root = root

        # Monitor with callback
        self.monitor = FolderMonitor(callback=self.handle_event)

        # =========================
        # STATUS VARIABLES
        # =========================
        self.status_var = tk.StringVar(value="Stopped")
        self.file_count_var = tk.StringVar(value="0")
        self.last_event_var = tk.StringVar(value="None")

        self.setup_window()
        self.create_widgets()

    # ===================================================
    # WINDOW SETUP
    # ===================================================
    def setup_window(self):
        self.root.title("File Integrity Monitoring System")
        self.root.geometry("900x600")
        self.root.minsize(800, 500)

    # ===================================================
    # GUI WIDGETS
    # ===================================================
    def create_widgets(self):

        self.main_frame = ttk.Frame(self.root, padding=15)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            self.main_frame,
            text="File Integrity Monitoring System",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        # =========================
        # Folder Selection
        # =========================
        self.path_frame = ttk.LabelFrame(
            self.main_frame,
            text="Folder Selection",
            padding=10
        )
        self.path_frame.pack(fill=tk.X, pady=10)

        self.path_var = tk.StringVar()

        ttk.Label(self.path_frame, text="Folder Path:").grid(row=0, column=0, padx=5, pady=5)

        ttk.Entry(
            self.path_frame,
            textvariable=self.path_var,
            width=70
        ).grid(row=0, column=1, padx=5, pady=5)

        ttk.Button(
            self.path_frame,
            text="Browse",
            command=self.browse_folder
        ).grid(row=0, column=2, padx=5, pady=5)

        # =========================
        # CONTROL PANEL
        # =========================
        self.control_frame = ttk.LabelFrame(
            self.main_frame,
            text="Controls",
            padding=10
        )
        self.control_frame.pack(fill=tk.X, pady=10)

        ttk.Button(
            self.control_frame,
            text="Start Monitoring",
            command=self.start_monitoring
        ).grid(row=0, column=0, padx=10)

        ttk.Button(
            self.control_frame,
            text="Stop Monitoring",
            command=self.stop_monitoring
        ).grid(row=0, column=1, padx=10)

        ttk.Button(
            self.control_frame,
            text="Export Logs",
            command=self.export_logs
        ).grid(row=0, column=2, padx=10)

        # =========================
        # STATUS PANEL
        # =========================
        self.status_frame = ttk.LabelFrame(
            self.main_frame,
            text="Monitoring Status",
            padding=10
        )
        self.status_frame.pack(fill=tk.X, pady=10)

        ttk.Label(self.status_frame, text="Status:").grid(row=0, column=0, sticky="w")
        ttk.Label(self.status_frame, textvariable=self.status_var).grid(row=0, column=1, sticky="w")

        ttk.Label(self.status_frame, text="Files Monitored:").grid(row=1, column=0, sticky="w")
        ttk.Label(self.status_frame, textvariable=self.file_count_var).grid(row=1, column=1, sticky="w")

        ttk.Label(self.status_frame, text="Last Event:").grid(row=2, column=0, sticky="w")
        ttk.Label(self.status_frame, textvariable=self.last_event_var).grid(row=2, column=1, sticky="w")

        # =========================
        # EVENT LOG
        # =========================
        self.log_frame = ttk.LabelFrame(
            self.main_frame,
            text="Real-Time Event Log",
            padding=10
        )
        self.log_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        self.scrollbar = ttk.Scrollbar(self.log_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.log_text = tk.Text(
            self.log_frame,
            height=15,
            yscrollcommand=self.scrollbar.set
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)

        self.scrollbar.config(command=self.log_text.yview)

        self.log_text.config(state=tk.DISABLED)

    # ===================================================
    # CALLBACK FROM MONITOR
    # ===================================================
    def handle_event(self, timestamp, event_type, file_path, hash_value):
        self.root.after(0, self._update_gui, timestamp, event_type, file_path)

    # ===================================================
    # GUI UPDATE
    # ===================================================
    def _update_gui(self, timestamp, event_type, file_path):

        self.status_var.set("Running")
        self.last_event_var.set(event_type)

        folder = self.path_var.get().strip()
        if folder:
            self.file_count_var.set(str(self.count_files(folder)))

        self.add_log(timestamp, event_type, file_path)

        self.show_alert(event_type, file_path)

    # ===================================================
    # LOG SYSTEM
    # ===================================================
    def add_log(self, timestamp, event_type, file_path):

        self.log_text.config(state=tk.NORMAL)

        if event_type == "Created":
            color = "green"
        elif event_type == "Modified":
            color = "blue"
        elif event_type == "Deleted":
            color = "red"
        else:
            color = "black"

        msg = f"[{timestamp}] {event_type.upper():<8} {file_path}\n"

        self.log_text.insert(tk.END, msg)

        self.log_text.tag_add(event_type, "end-2l", "end-1l")
        self.log_text.tag_config(event_type, foreground=color)

        self.log_text.see(tk.END)

        self.log_text.config(state=tk.DISABLED)

    # ===================================================
    # ALERT SYSTEM
    # ===================================================
    def show_alert(self, event_type, file_path):

        if event_type == "Created":
            title = "INFO - File Created"
            msg = f"New file created:\n{file_path}"

        elif event_type == "Modified":
            title = "WARNING - File Modified"
            msg = f"File modified:\n{file_path}"

        elif event_type == "Deleted":
            title = "CRITICAL - File Deleted"
            msg = f"File deleted:\n{file_path}"

        else:
            title = "INFO"
            msg = file_path

        messagebox.showinfo(title, msg)

    # ===================================================
    # BROWSE FOLDER
    # ===================================================
    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.path_var.set(folder)

    # ===================================================
    # START MONITORING
    # ===================================================
    def start_monitoring(self):

        folder = self.path_var.get().strip()

        if not folder:
            messagebox.showwarning("Error", "Select folder first")
            return

        try:
            self.monitor.start(folder)

            self.status_var.set("Running")
            self.file_count_var.set("0")
            self.last_event_var.set("Monitoring Started")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ===================================================
    # STOP MONITORING
    # ===================================================
    def stop_monitoring(self):

        try:
            self.monitor.stop()

            self.status_var.set("Stopped")
            self.file_count_var.set("0")
            self.last_event_var.set("Monitoring Stopped")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ===================================================
    # COUNT FILES
    # ===================================================
    def count_files(self, folder):

        import os
        total = 0

        for _, _, files in os.walk(folder):
            total += len(files)

        return total

    # ===================================================
    # EXPORT LOGS (PART 10)
    # ===================================================
    def export_logs(self):

        try:
            from modules.database import Database

            db = Database()
            logs = db.fetch_all()

            if not logs:
                messagebox.showwarning("No Data", "No logs to export")
                return

            os.makedirs("exports", exist_ok=True)

            filename = datetime.now().strftime("fim_logs_%Y-%m-%d_%H-%M-%S.csv")
            file_path = os.path.join("exports", filename)

            with open(file_path, "w", newline="") as f:
                writer = csv.writer(f)

                writer.writerow([
                    "ID",
                    "Timestamp",
                    "Event Type",
                    "Severity",
                    "File Path",
                    "Hash"
                ])

                for row in logs:
                    writer.writerow(row)

            messagebox.showinfo(
                "Export Successful",
                f"Logs saved to:\n{file_path}"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))
