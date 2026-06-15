import time

from modules.monitor import FolderMonitor


def show_event(timestamp, event_type, file_path, hash_value):
    print("\n----------------------------")
    print("Time :", timestamp)
    print("Event:", event_type)
    print("File :", file_path)
    print("Hash :", hash_value)


monitor = FolderMonitor(callback=show_event)

monitor.start("test_folder")

print("\nMonitoring test_folder...")
print("Press Ctrl+C to stop.\n")

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    monitor.stop()
