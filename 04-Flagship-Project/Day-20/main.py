from database import initialize_db, insert_log

initialize_db()
insert_log("2026-12-23 21:10:00", "192.0.2.20", "LOGIN_FAILED")
