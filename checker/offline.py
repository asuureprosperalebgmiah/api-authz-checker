"""Compare offline access decisions with the declared ownership policy."""

import argparse
import json
from pathlib import Path


def assess(case):
    owner = case.get("owner")
    principal = case.get("principal")
    observed = case.get("observed")
    if not owner or not principal:
        return None, "indeterminate"
    expected = "allow" if principal == owner else "deny"
    if observed not in {"allow", "deny"}:
        return expected, "indeterminate"
    return expected, "match" if observed == expected else "mismatch"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", type=Path, help="Policy in JSON-compatible YAML")
    parser.add_argument("fixtures", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    policy = json.loads(args.policy.read_text(encoding="utf-8"))
    if policy["version"] != 1:
        parser.error("Only policy version 1 is supported")
    rules = {rule["id"]: rule for rule in policy["rules"]}
    fixtures = json.loads(args.fixtures.read_text(encoding="utf-8"))
    rows = []
    for case in fixtures:
        rule = rules[case["rule"]]
        if rule["condition"] != "owner_only":
            parser.error("Only owner_only rules are supported")
        expected, result = assess(case)
        rows.append({
            "case": case["id"],
            "rule": rule["id"],
            "expected": expected,
            "observed": case.get("observed"),
            "result": result,
        })

    args.output_dir.mkdir(parents=True, exist_ok=True)
    report = {"evidence": "synthetic offline decisions", "cases": rows}
    (args.output_dir / "report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    markdown = [
        "# Offline policy check",
        "",
        "Inputs are synthetic access decisions.",
        "",
        "| Case | Rule | Expected | Observed | Result |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        markdown.append(
            "| " + " | ".join(str(value or "unknown") for value in row.values()) + " |"
        )
        print(f"{row['case']}: {row['result']}")
    (args.output_dir / "report.md").write_text(
        "\n".join(markdown) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
