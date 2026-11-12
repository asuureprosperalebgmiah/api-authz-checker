"""Run the full evaluation and write the results.

For each build listed in the evaluation file, the script runs the coverage
check once, runs the checker N times, scores every run against the ground
truth, scores a status-code-only baseline on the same runs, and times each run.
Outputs: results/evaluation.csv (one row per run) and results/summary.json.

Usage: python scripts/evaluate.py evaluation/vampi.yaml --runs 5 --out results
"""
import argparse
import csv
import json
import statistics
import sys
import time
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from checker import coverage as cov  # noqa: E402
from checker import live  # noqa: E402


def score(results, truth, baseline=False):
    if baseline:
        found = {(r["rule"], r["actor"], r.get("owner") or "") for r in results
                 if r.get("expected") == "deny" and r.get("evidence")
                 and 200 <= (r["evidence"][0]["status"] or 0) < 300}
    else:
        found = {(r["rule"], r["actor"], r.get("owner") or "") for r in results
                 if r["verdict"] == live.VIOLATION}
    return {"tp": len(found & truth), "fp": len(found - truth), "fn": len(truth - found)}


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("config", type=Path)
    p.add_argument("--runs", type=int, default=5)
    p.add_argument("--out", type=Path, default=Path("results"))
    args = p.parse_args()
    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    profile = yaml.safe_load(Path(cfg["target"]).read_text(encoding="utf-8"))
    policy = yaml.safe_load(Path(cfg["policy"]).read_text(encoding="utf-8"))
    truth_all = json.loads(Path(cfg["ground_truth"]).read_text(encoding="utf-8"))["violations"]
    args.out.mkdir(parents=True, exist_ok=True)

    rows, summary = [], {"config": str(args.config), "runs_per_build": args.runs, "builds": {}}
    for build in cfg["builds"]:
        name, url = build["name"], build["base_url"]
        spec = cov.load_openapi(build.get("openapi", url.rstrip("/") + "/openapi.json"))
        cov_rows, stale = cov.coverage(spec, policy)
        cov_counts = {s: sum(r["status"] == s for r in cov_rows) for s in ("tested", "exempt", "uncovered")}
        truth = {tuple(v) for v in truth_all[build["truth_key"]]}
        times = []
        for i in range(1, args.runs + 1):
            start = time.perf_counter()
            results = live.check(url, profile, policy)
            elapsed = time.perf_counter() - start
            times.append(elapsed)
            live.write_reports(results, {"target_name": profile["name"], "base_url": url,
                                         "policy": cfg["policy"], "started": f"run {i}"},
                               args.out / f"{name}-run{i}")
            s, b = score(results, truth), score(results, truth, baseline=True)
            rows.append({"build": name, "run": i, "cases": len(results),
                         "expected_violations": len(truth),
                         "tp": s["tp"], "fp": s["fp"], "fn": s["fn"],
                         "inconclusive": sum(r["verdict"] == live.INCONCLUSIVE for r in results),
                         "baseline_tp": b["tp"], "baseline_fp": b["fp"], "baseline_fn": b["fn"],
                         "seconds": round(elapsed, 2)})
        summary["builds"][name] = {
            "coverage": {**cov_counts, "stale": len(stale)},
            "expected_violations": len(truth),
            "runs": args.runs,
            "all_runs_identical_scores": len({(r["tp"], r["fp"], r["fn"], r["inconclusive"])
                                              for r in rows if r["build"] == name}) == 1,
            "seconds_median": round(statistics.median(times), 2),
            "seconds_max": round(max(times), 2),
        }
    with open(args.out / "evaluation.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
