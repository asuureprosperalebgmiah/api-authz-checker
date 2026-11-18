"""Score mutant runs (evaluation/MUTATION_PROTOCOL.md, sections 7 and 8).

    python scripts/score_mutants.py evaluation/mutants-vampi.json mutation-results/vampi \
        evaluation/mutants-crapi.json mutation-results/crapi --out mutation-results

Pairs of (labelled mutants file, run directory). For each oracle variant
(A status only, B response comparison, C evidence oracles) the script builds
the reference set from the reference runs of the unmodified application, decides
whether each mutant is killed, compares new violations with the labels, and
writes mutation-scores.csv (one row per mutant and variant) and
mutation-summary.md.
"""
import argparse
import csv
import difflib
import json
from collections import defaultdict
from pathlib import Path

VARIANTS = {"A": "status code only", "B": "response comparison", "C": "evidence oracles"}
SIMILARITY = 0.9      # fixed by the protocol, not tuned
CLASSES = ["in-policy", "exempt-operation", "untested-object", "outside-threat-model", "no-access-change"]


def key(r):
    return (r["rule"], r["actor"], r.get("owner") or "")


def test_evidence(r):
    return next((e for e in r.get("evidence", []) if e["actor"] == r["actor"]), None)


def violations(results, variant):
    """Cases each variant calls a violation; only cases the policy denies."""
    found = set()
    if variant == "C":
        return {key(r) for r in results if r["verdict"] == "violation"}
    # The authorised request in the same rule and object group: the owner's own
    # request for owner rules, the administrator's for role rules.
    allowed = {(r["rule"], r.get("owner") or ""): r for r in results if r.get("expected") == "allow"}
    for r in results:
        if r.get("expected") != "deny":
            continue
        ev = test_evidence(r)
        if ev is None or ev["status"] is None:
            continue
        if variant == "A":
            if 200 <= ev["status"] < 300:
                found.add(key(r))
            continue
        ref = allowed.get((r["rule"], r.get("owner") or ""))
        ref_ev = test_evidence(ref) if ref else None
        if ref_ev is None or ref_ev["status"] is None:
            continue
        if ev["status"] == ref_ev["status"]:
            a, b = ev.get("body_head", ev["body_excerpt"]), ref_ev.get("body_head", ref_ev["body_excerpt"])
            if difflib.SequenceMatcher(None, a, b).ratio() >= SIMILARITY:
                found.add(key(r))
    return found


def load(run_dir, name):
    return json.loads((run_dir / name / "report.json").read_text(encoding="utf-8"))["results"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pairs", nargs="+")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    rows, summary = [], defaultdict(lambda: defaultdict(lambda: [0, 0]))
    ref_info = []
    for mfile, rdir in zip(a.pairs[::2], a.pairs[1::2]):
        rdir = Path(rdir)
        mutants = json.loads(Path(mfile).read_text(encoding="utf-8"))["mutants"]
        refs = sorted(d.name for d in rdir.iterdir() if d.name.startswith("reference-run"))
        ref_results = [load(rdir, d) for d in refs]
        for v in VARIANTS:
            reference = set().union(*(violations(res, v) for res in ref_results))
            ref_info.append((mfile, v, len(refs), len(reference)))
            for m in mutants:
                run = rdir / m["id"] / "report.json"
                if not run.exists():
                    rows.append({"mutant": m["id"], "variant": v, "class": m["class"],
                                 "operator": m["operator"], "status": "not run"})
                    continue
                res = load(rdir, m["id"])
                inconclusive = sum(r["verdict"] == "inconclusive" for r in res)
                new = violations(res, v) - reference
                expected = {tuple(x) for x in m["expected_new_violations"]}
                killed = bool(new)
                rows.append({"mutant": m["id"], "variant": v, "class": m["class"],
                             "operator": m["operator"], "status": "run",
                             "killed": killed, "inconclusive_cases": inconclusive,
                             "new_violations": len(new),
                             "labelled_found": len(new & expected),
                             "labelled_missed": len(expected - new),
                             "unlabelled": "; ".join("/".join(k) for k in sorted(new - expected)),
                             "over_restricted": sum(r["verdict"] == "over-restricted" for r in res)
                             if v == "C" else ""})
                summary[(v, m["class"])][m["operator"]][0] += killed
                summary[(v, m["class"])][m["operator"]][1] += 1

    a.out.mkdir(parents=True, exist_ok=True)
    fields = ["mutant", "variant", "class", "operator", "status", "killed", "inconclusive_cases",
              "new_violations", "labelled_found", "labelled_missed", "unlabelled", "over_restricted"]
    with open(a.out / "mutation-scores.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    lines = ["# Mutation results", "",
             "Killed / labelled mutants per class and oracle variant (protocol sections 7 and 8).", "",
             "| Class | " + " | ".join(f"{k}. {n}" for k, n in VARIANTS.items()) + " |",
             "|---|---|---|---|"]
    for c in CLASSES:
        cells = []
        for v in VARIANTS:
            k = sum(x[0] for x in summary[(v, c)].values())
            n = sum(x[1] for x in summary[(v, c)].values())
            cells.append(f"{k} / {n}" if n else "–")
        lines.append(f"| {c} | " + " | ".join(cells) + " |")
    lines += ["", "In-policy mutants by operator:", "",
              "| Operator | " + " | ".join(VARIANTS) + " |", "|---|---|---|---|"]
    ops = sorted({o for v in VARIANTS for o in summary[(v, "in-policy")]})
    for o in ops:
        lines.append(f"| {o} | " + " | ".join(
            "{} / {}".format(*summary[(v, 'in-policy')][o]) for v in VARIANTS) + " |")
    lines += ["", "New violations that no label predicts (false positives unless a check of the code "
              "shows the label was wrong), and mutants affected:", ""]
    for v in VARIANTS:
        hits = [r for r in rows if r["variant"] == v and r.get("unlabelled")]
        n = sum(len(r["unlabelled"].split("; ")) for r in hits)
        lines.append(f"- {v}. {VARIANTS[v]}: {n} cases in {len(hits)} mutants"
                     + (f" ({', '.join(r['mutant'] for r in hits)})" if hits else ""))
    lines += ["", "Reference sets (union over the reference runs of the unmodified application):", ""]
    lines += [f"- {mf}, variant {v}: {n} runs, {size} violations" for mf, v, n, size in ref_info]
    (a.out / "mutation-summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
