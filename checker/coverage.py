"""Compare an access-control policy with an API's OpenAPI description.

Every operation (HTTP method + path) in the OpenAPI description must be either
tested by a policy rule or listed under `exempt` in the policy with a reason.
Anything else is reported as uncovered. Policy rules and exemptions that match
no documented operation are reported too, because they point at a policy that
has drifted from the API.

The OpenAPI description can be a local file (YAML or JSON) or a URL.
Exit code: 0 when every operation is accounted for and nothing is stale, 1 otherwise.
"""

import argparse
import json
import re
import sys
from pathlib import Path

import requests
import yaml

METHODS = {"get", "put", "post", "delete", "patch", "head", "options"}


def normalise(path):
    """Drop any query string and replace every {parameter} with {}, so that
    /books/{book} matches /books/{object} and /report?id={object} matches /report."""
    path = path.split("?", 1)[0]
    return re.sub(r"\{[^}]+\}", "{}", path.rstrip("/") or "/")


def load_openapi(source):
    if re.match(r"https?://", source):
        resp = requests.get(source, timeout=15)
        resp.raise_for_status()
        text = resp.text
    else:
        text = Path(source).read_text(encoding="utf-8")
    return yaml.safe_load(text)  # JSON is valid YAML


def operations(spec):
    base = ""
    servers = spec.get("servers") or []
    if servers:
        url = servers[0].get("url", "")
        base = re.sub(r"^https?://[^/]+", "", url).rstrip("/")
    ops = set()
    for path, item in (spec.get("paths") or {}).items():
        for method in item:
            if method.lower() in METHODS:
                ops.add((method.upper(), normalise(base + path)))
    return ops


def coverage(spec, policy):
    documented = operations(spec)
    tested = {(r["method"].upper(), normalise(r["path"])): r["id"] for r in policy["rules"]}
    exempt = {(e["method"].upper(), normalise(e["path"])): e["reason"]
              for e in policy.get("exempt", [])}
    rows = []
    for op in sorted(documented):
        if op in tested:
            rows.append({"method": op[0], "path": op[1], "status": "tested", "by": tested[op]})
        elif op in exempt:
            rows.append({"method": op[0], "path": op[1], "status": "exempt", "by": exempt[op]})
        else:
            rows.append({"method": op[0], "path": op[1], "status": "uncovered", "by": ""})
    stale = [{"method": m, "path": p, "status": "stale rule", "by": tested.get((m, p)) or exempt.get((m, p))}
             for (m, p) in sorted(set(tested) | set(exempt)) if (m, p) not in documented]
    return rows, stale


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--openapi", required=True, help="OpenAPI file path or URL")
    p.add_argument("--policy", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True, help="directory for coverage.json and coverage.md")
    args = p.parse_args()

    spec = load_openapi(args.openapi)
    policy = yaml.safe_load(args.policy.read_text(encoding="utf-8"))
    rows, stale = coverage(spec, policy)
    counts = {s: sum(r["status"] == s for r in rows) for s in ("tested", "exempt", "uncovered")}
    counts["documented_operations"] = len(rows)
    counts["stale"] = len(stale)

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "coverage.json").write_text(
        json.dumps({"openapi": args.openapi, "policy": str(args.policy), "counts": counts,
                    "operations": rows, "stale": stale}, indent=2) + "\n", encoding="utf-8")
    lines = [f"# Policy coverage: {spec.get('info', {}).get('title', 'API')}", "",
             f"- OpenAPI: `{args.openapi}`", f"- Policy: `{args.policy}`",
             "- " + "; ".join(f"{k}: {v}" for k, v in counts.items()), "",
             "| Method | Path | Status | Rule or reason |", "|---|---|---|---|"]
    lines += [f"| {r['method']} | `{r['path']}` | {r['status']} | {r['by']} |" for r in rows + stale]
    (args.out / "coverage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(counts))
    sys.exit(0 if counts["uncovered"] == 0 and not stale else 1)


if __name__ == "__main__":
    main()
