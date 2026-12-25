# Day 22 — Suspicious activity detection
Copy detector.py into the Day 21 LogSentinel project with its initialized and populated database. Run python -c "from detector import detect_suspicious_activity; detect_suspicious_activity()".
Counts failed logins per IP using a dictionary and alerts at three or more. Learner confirmed alert output and correctly identified that two attempts do not trigger an alert. Exact count was not supplied. Local execution was not independently tested.
Limitations: counts all historical records, including duplicates; no time window. Alerts are indicators, not proof of attacks.
