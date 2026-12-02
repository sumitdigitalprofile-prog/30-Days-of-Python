# Day 01 — Python Objects and Copying

December 2, 2026

## Concepts
- Assignment binds names to objects; it does not copy a list.
- Lists are mutable; integers are immutable.
- `list.copy()` creates a shallow copy: nested objects remain shared.
- `copy.deepcopy()` recursively copies nested lists in this example.

## Practice
Four prediction questions were answered correctly. The final exercise initially used a shallow copy, then was corrected to use `copy.deepcopy()`.

## Takeaway
Assignment shares; shallow copy separates the outer list; deep copy separates nested lists in this example.
