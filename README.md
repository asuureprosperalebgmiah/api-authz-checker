# API Authorisation Checker

This repository records the Day 1 work for **Design and Implementation of an Automated API Access Control Vulnerability Detection Tool**. The initial policy covers object ownership for book reads. The proof of concept compares that policy against synthetic access decisions offline.

From the repository root:

```text
python -m checker.offline policy.yaml evidence/day01/synthetic-decisions.json --output-dir evidence/day01
```

The reports distinguish policy matches, mismatches and indeterminate decisions. A mismatch in a synthetic fixture verifies the comparison logic. See [the evidence index](evidence/INDEX.md) for the status of live acceptance checks.
