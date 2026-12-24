import sqlite3

def initialize_db():
    conn = sqlite3.connect("data/logsentinel.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            ip_address TEXT NOT NULL,
            event_type TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

def insert_log(timestamp, ip_address, event_type):
    conn = sqlite3.connect("data/logsentinel.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO security_logs (timestamp, ip_address, event_type)
        VALUES (?, ?, ?)
    """, (timestamp, ip_address, event_type))
    conn.commit()
    conn.close()
    print("Log inserted successfully!")

def view_logs():
    conn = sqlite3.connect("data/logsentinel.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM security_logs")
    records = cursor.fetchall()
    for record in records:
        print(record)
    conn.close()
