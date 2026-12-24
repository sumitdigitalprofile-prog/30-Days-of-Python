# Day 21 — Log parsing and database integration
Parse simulated security logs using regex, skip nonmatching lines, insert matching records with parameterized SQL and retrieve records. Practiced fixing import and indentation errors. Learner confirmed local output; not independently executed.
## Run
Create a data directory in this folder, run python main.py, then python -c "from database import view_logs; view_logs()".
## Limitations
Repeated runs insert duplicates. Regex checks format only, not actual IP/date validity. Sample logs are simulated.
