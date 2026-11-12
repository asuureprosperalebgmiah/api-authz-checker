"""Score a checker report against the ground truth.

Usage: python scripts/score.py evidence/ground_truth.json <vulnerable|secured> <report.json>

A case is identified by (rule, caller, owner). True positive: reported as a
violation and listed in the ground truth. False positive: reported as a
violation but not listed. False negative: listed but not reported.
Inconclusive cases are counted separately and never as passes.
"""
import json
import sys

truth_file, build, report_file = sys.argv[1:4]
truth = {tuple(v) for v in json.load(open(truth_file, encoding="utf-8"))["violations"][build]}
results = json.load(open(report_file, encoding="utf-8"))["results"]
found = {(r["rule"], r["actor"], r.get("owner") or "") for r in results if r["verdict"] == "violation"}
inconclusive = sum(r["verdict"] == "inconclusive" for r in results)

tp, fp, fn = len(found & truth), len(found - truth), len(truth - found)
print(json.dumps({"build": build, "cases": len(results), "expected_violations": len(truth),
                  "true_positives": tp, "false_positives": fp, "false_negatives": fn,
                  "inconclusive": inconclusive,
                  "unexpected": sorted(found - truth), "missed": sorted(truth - found)}))
sys.exit(0 if fp == fn == inconclusive == 0 else 1)
