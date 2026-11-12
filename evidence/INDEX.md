# Evidence index

| Check | Evidence | Result |
|---|---|---|
| a. VAmPI vulnerable mode, BOLA detected in 5 of 5 runs | No live execution evidence | Pending |
| b. VAmPI secure mode, 0 findings in 5 runs and response status recorded | No live execution evidence | Pending |
| c. Sample report from vulnerable run | [Offline report](day01/report.md) covers synthetic decisions only | Pending |
| d. VAmPI image digest, Python version and package versions | [Environment](ENVIRONMENT.md) records the offline runtime. VAmPI digest pending | Partial |
| Password change, user deletion and debug responses | No live execution evidence | Pending |
| Offline policy logic and report generation | [Run log](day01/spike.txt), [synthetic inputs](day01/synthetic-decisions.json), [JSON report](day01/report.json) | Pass |
