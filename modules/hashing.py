"""
Hashing module for the File Integrity Monitoring project.

This module calculates SHA-256 hashes for files.
"""

import hashlib
import os


def calculate_hash(file_path):
    """
    Calculate the SHA-256 hash of a file.

    Parameters:
        file_path (str): Full path to the file.

    Returns:
        str | None:
            SHA-256 hash if successful,
            None if the file cannot be read.
    """

    # Check if the path exists
    if not os.path.exists(file_path):
        return None

    # Check that it is a file, not a directory
    if not os.path.isfile(file_path):
        return None

    # Create a SHA-256 hash object
    sha256 = hashlib.sha256()

    try:
        # Open the file in binary mode
        with open(file_path, "rb") as file:

            # Read the file in 4096-byte chunks
            while True:

                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        # Return the hexadecimal hash
        return sha256.hexdigest()

    except (PermissionError, OSError) as error:
        print(f"Hashing Error: {error}")
        return None
