import sqlite3
from alerts import classify_risk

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
        risk = classify_risk(count)
        print(f"IP Address: {ip}")
        print(f"Failed Attempts: {count}")
        print(f"Risk Level: {risk}")
        print("-" * 30)
    conn.close()
