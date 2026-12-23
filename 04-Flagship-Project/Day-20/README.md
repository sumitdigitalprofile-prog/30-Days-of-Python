# Day 20 — LogSentinel: SQLite Database Setup

Created a modular Python project with a virtual environment, initialized a SQLite security_logs table, and inserted a sample failed-login event using parameterized SQL. Practiced debugging SQL syntax and Python import errors.

## Run
From this directory, create a data folder (mkdir data), then run python main.py. SQLite is included with Python. Each run inserts another sample record.

## Learning
- commit saves pending changes; close releases the connection.
- Question marks bind values as data, helping prevent SQL injection.
- Local execution success was reported by the learner; not independently tested.
