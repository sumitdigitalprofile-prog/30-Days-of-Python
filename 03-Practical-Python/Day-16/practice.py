import re

phone = "9876543210"

if re.fullmatch(r"[6-9]\d{9}", phone):
    print("Valid phone number")
else:
    print("Invalid phone number")
