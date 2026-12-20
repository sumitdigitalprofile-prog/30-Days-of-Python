import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE students (
    name TEXT,
    marks INTEGER
)
""")

cursor.execute(
    "INSERT INTO students VALUES (?, ?)",
    ("Sumit", 85)
)

conn.commit()

cursor.execute("SELECT * FROM students")
print(cursor.fetchall())

conn.close()
