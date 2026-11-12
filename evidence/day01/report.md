# Offline policy check

Inputs are synthetic access decisions.

| Case | Rule | Expected | Observed | Result |
|---|---|---|---|---|
| owner-read | book-read-owner-only | allow | allow | match |
| non-owner-denied | book-read-owner-only | deny | deny | match |
| non-owner-allowed | book-read-owner-only | deny | allow | mismatch |
| owner-denied | book-read-owner-only | allow | deny | mismatch |
| missing-decision | book-read-owner-only | deny | unknown | indeterminate |
