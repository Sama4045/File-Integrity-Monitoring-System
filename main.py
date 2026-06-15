"""
Main entry point for the File Integrity Monitoring project.
"""

import tkinter as tk

from modules.gui import FIMGUI


def main():
    """
    Start the application.
    """

    root = tk.Tk()

    FIMGUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()
