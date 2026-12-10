crAPI reviewer pack | archived evaluation, not a live rerun

Five local runs were recorded on 12 November 2026. This pack lets a reviewer reproduce the verdict totals and the evidence-oracle scores offline. Unzip all files into a folder, open a terminal there, and run: python verify_offline.py (Python 3, standard library only). No service starts, no requests are sent, and no packages need installing.

Scope and source:
- crAPI release v1.1.6, commit 700f03d. Some filenames retain 1.1.5 because the upstream VERSION file still had that value.
- Checker implementation reviewed: 78c704c60008eb5d6ebe552c22779ab18964ec94.
- Policy first committed at 8cb05d8. Exact archived hashes and local comparisons are in original-provenance.json.
- Technical handoff: https://github.com/asuureprosperalebgmiah/api-authz-checker/blob/0638353b2597f457455e96fcffe241021e71c408/evidence/closeout/TECHNICAL_HANDOFF.md

Case data are intentionally limited to opaque scoring identifiers and verdicts extracted from the archived JSON reports. The same identifier represents the original scoring key (rule, caller, owner) across runs and in the expected labels. Request and response bodies, API routes, original identities, credentials and executable API setup are omitted. The expected labels were recorded in the project and are not independently re-adjudicated here. Pack hashes are separate from hashes of the original evidence.

Per run: 80 cases, 18 allowed, 38 enforced, 2 over-restricted, 22 confirmed violations, 0 inconclusive. Compared with the expected labels: 22 true positives, 0 false positives, 0 false negatives. The separately recorded coverage inventory has 44 operations: 12 tested, 32 exempt, none uncovered or stale. Exempt means accounted for, not tested.

This verifies recorded-score reproducibility, not the underlying oracle evidence for every individual case, the live environment, or new executions.
