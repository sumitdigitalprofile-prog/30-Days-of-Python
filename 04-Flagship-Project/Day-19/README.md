# Day 19 — LogSentinel

Planned a defensive cybersecurity log analyzer: log input → parser → rule-based detection → SQLite → Streamlit dashboard. Only the basic failed-login counter is implemented today.

Practice: count failed events in synthetic logs and alert at three or more total failures. This is an illustrative threshold, not proof of an attack. Per-IP grouping and time windows are future work.

Quiz and code review completed; runtime testing not performed.
