# Evidence index

| Check | Evidence | Result |
|---|---|---|
| a. Vulnerable build: BOLA on `/books/v1/{book}` detected in 5 of 5 runs | [Run log](day01/live-runs.txt), [scores](day01/score-runs.txt), [sample report](day01/live-vulnerable-report.md) | Pass in Claude's workspace (5 runs) and with Docker on Prosper's machine ([run log](day01/docker-run.txt)) |
| b. Secured build: 0 findings for that rule in 5 of 5 runs; status code recorded (HTTP 404) | [Run log](day01/live-runs.txt), [sample report](day01/live-secured-report.md) | Pass in Claude's workspace (5 runs) and with Docker on Prosper's machine ([run log](day01/docker-run.txt)) |
| c. Sample report from a vulnerable run | [Markdown](day01/live-vulnerable-report.md), [JSON](day01/live-vulnerable-report.json) | Pass |
| d. VAmPI image digest, Python and package versions | [Environment](ENVIRONMENT.md): image `sha256:0a5a224b…` pinned in compose.yaml | Pass |
| Password change, user delete and debug endpoint behaviour | Included as policy rules; see [ground truth](GROUND_TRUTH.md) and the reports | Pass in both environments |
| All rules scored against the ground truth, 5 runs per build | [Scores](day01/score-runs.txt): vulnerable 11 of 11, secured 3 of 3, 0 false positives, 0 false negatives, 0 inconclusive in every run | Pass in Claude's workspace |
| Same scoring on the Docker image, Prosper's machine | [Run log](day01/docker-run.txt), [vulnerable report](day01/docker-vulnerable-report.md), [secured report](day01/docker-secured-report.md): vulnerable 11 of 11, secured 3 of 3, 0 false positives, 0 false negatives, 0 inconclusive | Pass |
| Status-code-only baseline on the same runs | [Baseline](day01/baseline-status-only.txt): 4 false positives on the secured build (password change) | Recorded |
| Offline policy logic and report generation (synthetic inputs) | [Run log](day01/spike.txt), [inputs](day01/synthetic-decisions.json), [JSON report](day01/report.json) | Pass |
| Day 2: coverage check finds operations the policy does not cover | [Initial policy](day02/coverage-initial-policy.md): 14 operations, 4 tested, 10 uncovered | Pass (the check found a real gap: email change) |
| Day 2: every documented operation tested or exempt with a reason | [Final policy](day02/coverage-final-policy.md): 5 tested, 9 exempt, 0 uncovered, 0 stale | Pass in Claude's workspace |
| Day 2: one-command evaluation, 5 runs per build, 5 rules | [Results](day02/workspace-results/evaluation.csv), [summary](day02/workspace-results/summary.json), [notes](day02/notes.txt): vulnerable 11 of 11, secured 3 of 3, 0 false positives, 0 false negatives, 0 inconclusive, identical across runs; status-only baseline 4 and 8 false positives; median 1.4 s and 1.5 s per run | Pass in Claude's workspace and with Docker on Prosper's machine ([results](../results/evaluation.csv), commit 3749eee): identical scores; median 8.1 s (vulnerable) and 8.6 s (secured) per run over 127.0.0.1 |
| Day 3: engine supports a target without a reset endpoint (new accounts per rule, MailHog step, ID capture, file upload, follow-ups as a chosen identity); VAmPI scores unchanged | [Notes](day03/notes.txt); VAmPI regression in Claude's workspace, 2 runs per build: vulnerable 11 of 11, secured 3 of 3, 0 false positives, 0 inconclusive | Pass in Claude's workspace |
| Day 3: crAPI policy pre-registered and covers every documented operation | [Coverage](day03/coverage-crapi-policy.md): 44 operations, 12 tested, 32 exempt, 0 uncovered, 0 stale; SHA-256 of the policy in [notes](day03/notes.txt) | Pass; commit before first run pending |
