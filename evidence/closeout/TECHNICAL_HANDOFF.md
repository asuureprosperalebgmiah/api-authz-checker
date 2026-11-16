# API Authorisation Checker Technical Handoff

**Evidence review date** 16 November 2026
**Implementation reviewed** `78c704c60008eb5d6ebe552c22779ab18964ec94`
**Project** Design and Implementation of an Automated API Access Control Vulnerability Detection Tool

The checker has implemented policy-based BOLA and BFLA assessment, evidence-backed verdicts, JSON and Markdown reports, OpenAPI coverage comparison, and evaluation on VAmPI and crAPI. The milestone achieved here is the review and reconciliation of the available run evidence. The original lab runs were recorded on 12 November. This handoff adds an offline verification of those results.

## Verified evaluation results

Figures below are per run, except runtime statistics which summarise five runs per build. The saved cases were consistent in counts and scores across those repetitions.

| Build | Runs | Cases per run | Expected violations | Checker TP / FP / FN | Status-only TP / FP / FN | Inconclusive | Over-restricted | Median / max runtime |
|---|---:|---:|---:|---|---|---:|---:|---|
| VAmPI vulnerable | 5 | 32 | 11 | 11 / 0 / 0 | 11 / 4 / 0 | 0 | 0 | 8.10 / 8.62 s |
| VAmPI secured | 5 | 32 | 3 | 3 / 0 / 0 | 3 / 8 / 0 | 0 | 0 | 8.61 / 10.48 s |
| crAPI | 5 | 80 | 22 | 22 / 0 / 0 | 22 / 3 / 0 | 0 | 2 | 20.09 / 21.85 s |

TP = true positives, FP = false positives, FN = false negatives, against the stored source-derived expected-violation labels. The secured VAmPI build had zero findings for the original book ownership case, with HTTP 404 recorded. Its three expected violations concern other cases in the wider suite. crAPI's two over-restricted cases are a separate verdict category.

The CSV covers 720 recorded case executions across 15 saved reports. Repetition measures consistency on the same case sets. For coverage, VAmPI tested 5 of 14 documented operations and exempted 9. crAPI tested 12 of 44 and exempted 32. Both coverage reports list zero uncovered and zero stale entries. Exemptions account for an operation in the policy inventory and supply no test outcome for it.

## How the evidence was checked

1. Parsed all six Python source files for syntax.
2. Read each saved JSON report and checked for duplicate case identities within it. The identity used was the combination of rule, actor and owner. Counted all verdicts and checked that the counts sum to the report's case count.
3. Compared reported violations against the stored expected cases. Recomputed the status-only baseline on the same saved cases, using HTTP 2xx for expected-deny cases, and checked both scores against all saved evaluation CSV rows.
4. Compared the saved run IDs, median and maximum timings against both summary files. Timings are the existing execution records.
5. Computed SHA-256 hashes of 56 input files, including both ground-truth sets, policy and environment files, code, both result summaries and all 30 original JSON and Markdown per-run reports.

## Evidence map

| Evidence | Location relative to the repository root |
|---|---|
| Per-run scores and verdict counts independently recalculated from saved reports | `evidence/closeout/verified-runs.csv` |
| Original input checksums | `evidence/closeout/source-files.sha256` |
| Original run summaries, CSVs and individual reports | `results/` and `results-crapi/` in the Documents working copy |
| Expected outcomes and supporting provenance | `evidence/GROUND_TRUTH.md`, `evidence/GROUND_TRUTH_CRAPI.md`, and the paired JSON files |
| Coverage reports | `evidence/day02/coverage-final-policy.md`, `evidence/day03/coverage-crapi-policy.md` |
| Environment, versions and deviations | `evidence/ENVIRONMENT.md`, `evidence/DEVIATIONS.md` |
| Early VAmPI evidence and cross-environment reproduction records | `evidence/day01/`, `evidence/day02/workspace-results/` |

The crAPI raw reports remain in the local working copy. This closeout bundles their verified counts and file hashes. An initial pattern scan found email-shaped values in ten report files. Review raw excerpts before sharing them. The source-derived expected labels were used as recorded, and this review did not independently re-adjudicate them. The first-round crAPI policy was committed at `8cb05d8` and the request-format correction before evaluation is recorded at `78c704c`. Use the deviation record when describing that chronology.

## Release decisions still open

| Check | Status |
|---|---|
| Agreed core functionality | Implemented and supported by earlier recorded lab runs. |
| Saved evaluation evidence and arithmetic | Reconciled on 16 November. |
| Rebuild and live demo from the chosen release checkout | Prior Docker evidence exists. A fresh release rehearsal has yet to be witnessed for this review. |
| Exit behaviour when the only results are inconclusive or over-restricted | The source currently returns success unless it reports a confirmed violation. Document the meaning of exit code zero or change it if the capstone expects a CI assurance gate. |
| Sharing raw crAPI evidence | Review for personal or credential-like values. Use the aggregate CSV for report preparation now. |

The report can use the verified run table immediately. Keep the claims bounded to the recorded configuration, declared policies and recorded test cases. The comparison measures the difference between the two evidence criteria on these cases.
