import sqlite3

conn = sqlite3.connect(
    "store.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    visitor_id TEXT,
    event_type TEXT,
    zone TEXT,
    camera_id TEXT,
    event_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()