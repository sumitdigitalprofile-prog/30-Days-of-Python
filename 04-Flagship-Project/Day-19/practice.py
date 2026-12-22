logs = [
    "LOGIN_SUCCESS 192.0.2.10",
    "LOGIN_FAILED 192.0.2.20",
    "LOGIN_FAILED 192.0.2.20",
    "LOGIN_SUCCESS 192.0.2.30",
    "LOGIN_FAILED 192.0.2.20"
]

failed_attempts = 0
for log in logs:
    if "LOGIN_FAILED" in log:
        failed_attempts += 1

print("Failed attempts:", failed_attempts)
if failed_attempts >= 3:
    print("Alert: Suspicious activity")
else:
    print("Normal activity")
