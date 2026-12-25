import sqlite3

def detect_suspicious_activity():
    conn = sqlite3.connect("data/logsentinel.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT ip_address FROM security_logs
        WHERE event_type = 'LOGIN_FAILED'
    """)
    records = cursor.fetchall()
    failed_attempts = {}
    for record in records:
        ip = record[0]
        failed_attempts[ip] = failed_attempts.get(ip, 0) + 1
    for ip, count in failed_attempts.items():
        if count >= 3:
            print(f"ALERT: {ip} - {count} failed attempts")
    conn.close()
