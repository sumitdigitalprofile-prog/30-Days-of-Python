from parser import parse_log
from database import initialize_db, insert_log

initialize_db()
with open("logs/sample.log", "r") as file:
    for line in file:
        result = parse_log(line)
        if result:
            timestamp, ip_address, event_type = result
            insert_log(timestamp, ip_address, event_type)
        else:
            print("Invalid log:", line.strip())
print("Log processing completed!")
