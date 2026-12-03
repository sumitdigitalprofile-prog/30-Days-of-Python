# Day 02 — Functions and Arguments

December 3, 2026

- `print()` displays a value; `return` passes a value back to the caller. Without an explicit return, a function returns None.
- Parameters receive arguments. Default values are used when arguments are omitted.
- `*args` collects positional arguments into a tuple; `**kwargs` collects keyword arguments into a dictionary.
- Mutable default values are evaluated once at function definition. Use None and initialize a fresh list inside the function when needed.

## Practice reflection
Initially confused print with return, then correctly predicted a returned value. Wrote a variadic sum function with a parameter spelling mismatch; corrected example provided and correctly predicted zero for an empty argument tuple. Correctly explained why a mutable list default is reused.
