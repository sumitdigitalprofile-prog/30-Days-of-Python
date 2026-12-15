from datetime import date, timedelta

today = date.today()
deadline = today + timedelta(days=7)

print("Today:", today)
print("Deadline:", deadline)
