# Day 24 — Streamlit Security Dashboard

Copy dashboard.py into the existing LogSentinel project root alongside Day 23 alerts.py. Requires the populated data/logsentinel.db from earlier days.

Install: python -m pip install -r requirements.txt
Run: python -m streamlit run dashboard.py

Features: security log table, total/failed/successful login metrics, event frequency bar chart, per-IP failed login counts and experimental risk classification.

Verification: learner correctly answered that filtering 8 failed events from 20 logs returns 8 rows, and confirmed all three final dashboard features work locally. No independent runtime test performed.

Limitations: historical counts may include duplicate imports; no time window or live monitoring; risk thresholds are illustrative, not confirmed threat severity. Dependencies are unpinned.
