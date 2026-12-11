# Day 10 — Python Decorators

Date: 11 December 2026

## Concepts
- Functions are objects and can be assigned to variables or passed as arguments.
- A decorator takes a function and returns a replacement callable, commonly a wrapper.
- `@logger` is equivalent to assigning `study = logger(study)` after defining `study`.
- A wrapper can run extra code before and after the original function, or transform its return value.
- Return the wrapper itself, not `wrapper()`, when defining this decorator.

## Practice
Function Execution Logger (`practice.py`). Run with `python practice.py`.

Expected output:
```text
Execution Started
Learning Python
Execution Completed
```

## Learning verification
Quiz: 4/4 correct. Practical blanks (`func()` and `wrapper`) answered correctly; indentation corrected during review. This example wraps a no-argument function and does not preserve a return value. Code reviewed; runtime testing not recorded.

Python fundamentals phase complete.
