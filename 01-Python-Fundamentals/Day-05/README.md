# Day 05 — File Handling

- `r`: read an existing file; missing files raise FileNotFoundError.
- `w`: create or truncate a file.
- `a`: create or append to a file.
- `read()` reads remaining content; `readline()` reads one line; `readlines()` returns remaining lines as a list.
- At EOF, read returns an empty string. `seek(0)` resets the position.
- `with open()` automatically closes the file when the block exits.
- `write()` saves text; use `\n` for line breaks.

## Mini Expense Tracker
Accept expense name and amount, append a record, display saved records, and handle FileNotFoundError. The learner corrected file-pointer misconceptions and correctly explained why append mode preserves previous records. Indentation was corrected during review. Amounts are stored as text; numeric validation and totals are not implemented. Code reviewed logically, not runtime tested.
