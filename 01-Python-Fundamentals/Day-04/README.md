# Day 04 — Exception Handling

- `try`: code that may raise an exception.
- `except`: handles the first matching exception.
- `else`: runs when try completes without an exception.
- `finally`: runs whether an exception occurs or not during normal Python execution.
- `raise`: explicitly raises an exception.

Examples: `10 / 0` raises ZeroDivisionError; `int('hello')` raises ValueError; comparing a string with an integer using `>` raises TypeError.

## Practice: Mini ATM
Validate positive withdrawals and sufficient balance, handle invalid numeric input, deduct only on success, and always print transaction completion.

Learning correction: input() returns a string; finally also executes after a handled exception. The learner corrected both misconceptions and completed the final output prediction.

The practice uses float for learning; production financial software should use Decimal and validate finite values.
