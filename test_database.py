from modules.database import Database

db = Database()

db.insert_event(
    "2026-06-14 18:30:00",
    "Created",
    "/home/kali/FIM_Project/test_folder/example.txt",
    "ABC123HASH"
)

print("Total Events:", db.get_total_events())

events = db.get_all_events()

for event in events:
    print(event)


