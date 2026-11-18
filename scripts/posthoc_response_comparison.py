"""POST-HOC sensitivity analysis of oracle variant B (response comparison).

Not part of the pre-registered protocol. Written after the mutation results
were seen, to test whether variant B's result depends on two features of this
evaluation rather than on the heuristic itself:

  B1  mask per-case values before comparing (the checker creates a new object,
      marker and account for every test case, whereas a replay tool compares two
      requests for the same object);
  B2  B1, and compare only when the authorised caller's request succeeded
      (HTTP 2xx), so that two refusals are never read as a bypass.

The scoring rules are otherwise those of protocol sections 7 and 8.

    python scripts/posthoc_response_comparison.py evaluation/mutants-vampi.json mutation-results/vampi \
        evaluation/mutants-crapi.json mutation-results/crapi --out mutation-results/posthoc-variant-b.md
"""
import argparse
import difflib
import json
import re
from pathlib import Path

import score_mutants as sm

MASKS = [
    (r"eyJ[\w-]+\.[\w-]+\.[\w-]+", "<jwt>"),
    (r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "<uuid>"),
    (r"cc-?[0-9a-f]{8,12}", "<marker>"),
    (r"book-[0-9a-f]{8}", "<object>"),
    (r"[\w.+-]+@[\w-]+\.[\w.]+", "<email>"),
    (r"\d{4}-\d{2}-\d{2}[T ][\d:.]+", "<time>"),
    (r"\b\d+\b", "<n>"),
]


def mask(text):
    for rx, rep in MASKS:
        text = re.sub(rx, rep, text)
    return text


def violations_b(results, require_ok):
    found = set()
    allowed = {(r["rule"], r.get("owner") or ""): r for r in results if r.get("expected") == "allow"}
    for r in results:
        if r.get("expected") != "deny":
            continue
        ev = sm.test_evidence(r)
        ref = allowed.get((r["rule"], r.get("owner") or ""))
        ref_ev = sm.test_evidence(ref) if ref else None
        if not ev or not ref_ev or ev["status"] is None or ev["status"] != ref_ev["status"]:
            continue
        if require_ok and not 200 <= ref_ev["status"] < 300:
            continue
        a, b = mask(ev.get("body_head", "")), mask(ref_ev.get("body_head", ""))
        if difflib.SequenceMatcher(None, a, b).ratio() >= sm.SIMILARITY:
            found.add(sm.key(r))
    return found


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pairs", nargs="+")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    variants = {"B1": False, "B2": True}
    tally = {v: {"killed": 0, "in_policy": 0, "fp_cases": 0, "fp_mutants": [], "ref": []} for v in variants}
    per_op = {}
    for mfile, rdir in zip(a.pairs[::2], a.pairs[1::2]):
        rdir = Path(rdir)
        mutants = json.loads(Path(mfile).read_text(encoding="utf-8"))["mutants"]
        refs = [sm.load(rdir, d.name) for d in sorted(rdir.iterdir()) if d.name.startswith("reference-run")]
        for v, req in variants.items():
            reference = set().union(*(violations_b(r, req) for r in refs))
            tally[v]["ref"].append(f"{Path(mfile).name}: {len(reference)}")
            for m in mutants:
                if not (rdir / m["id"] / "report.json").exists():
                    continue
                new = violations_b(sm.load(rdir, m["id"]), req) - reference
                expected = {tuple(x) for x in m["expected_new_violations"]}
                if m["class"] == "in-policy":
                    tally[v]["in_policy"] += 1
                    tally[v]["killed"] += bool(new)
                    s = per_op.setdefault(m["operator"], {k: [0, 0] for k in variants})
                    s[v][0] += bool(new)
                    s[v][1] += 1
                extra = new - expected
                if extra:
                    tally[v]["fp_cases"] += len(extra)
                    tally[v]["fp_mutants"].append(m["id"])
    lines = ["# Post-hoc sensitivity analysis of variant B (not pre-registered)", "",
             "B1 masks per-case values (markers, object names, e-mail addresses, UUIDs, tokens, times, "
             "numbers) before the similarity comparison. B2 also compares only when the authorised "
             "caller's request succeeded. Threshold 0.9 as in the protocol.", "",
             "| Variant | In-policy mutants killed | Unlabelled new violations | Mutants with them | "
             "Reference-set size |", "|---|---|---|---|---|"]
    for v, t in tally.items():
        lines.append(f"| {v} | {t['killed']} / {t['in_policy']} | {t['fp_cases']} | "
                     f"{', '.join(t['fp_mutants']) or '–'} | {'; '.join(t['ref'])} |")
    lines += ["", "| Operator | B1 | B2 |", "|---|---|---|"]
    for op, s in sorted(per_op.items()):
        lines.append(f"| {op} | {s['B1'][0]} / {s['B1'][1]} | {s['B2'][0]} / {s['B2'][1]} |")
    a.out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
