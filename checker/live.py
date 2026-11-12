"""Test a REST API against a declared access-control policy.

For every rule, the checker sends the same request as each identity (and as an
unauthenticated caller), then decides whether the API's behaviour matches the
policy. A violation is recorded only when an oracle confirms it: leaked data in
the response, or a change of state checked by a separate request. Status codes
are recorded as evidence but never decide a verdict on their own.

Authorised use only: by default the checker refuses any target that is not on
this machine (localhost, 127.0.0.1, ::1).
"""

import argparse
import datetime as dt
import ipaddress
import json
import secrets
import socket
import sys
from pathlib import Path
from urllib.parse import urlparse

import requests
import yaml

ANONYMOUS = "anonymous"
EXCERPT = 300

# Verdicts
VIOLATION = "violation"          # unauthorised caller succeeded (vulnerability)
ENFORCED = "enforced"            # unauthorised caller was stopped
ALLOWED = "allowed"              # authorised caller succeeded
OVER_RESTRICTED = "over-restricted"  # authorised caller was stopped
INCONCLUSIVE = "inconclusive"    # setup or check failed; no claim either way


def is_local(host):
    try:
        addresses = {info[4][0] for info in socket.getaddrinfo(host, None)}
    except socket.gaierror:
        return False
    return all(ipaddress.ip_address(a.split("%")[0]).is_loopback for a in addresses)


def fill(template, values):
    """Substitute {name} placeholders in strings, dicts and lists."""
    if isinstance(template, str):
        out = template
        for key, value in values.items():
            out = out.replace("{" + key + "}", str(value))
        return out
    if isinstance(template, dict):
        return {k: fill(v, values) for k, v in template.items()}
    if isinstance(template, list):
        return [fill(v, values) for v in template]
    return template


class Target:
    def __init__(self, base_url, profile):
        self.base = base_url.rstrip("/")
        self.profile = profile
        self.http = requests.Session()

    def call(self, method, path, token=None, body=None):
        headers = {}
        if token:
            login = self.profile["login"]
            headers[login["header"]] = f'{login["scheme"]} {token}'.strip()
        resp = self.http.request(method, self.base + path, json=body,
                                 headers=headers, timeout=15)
        return resp

    def reset(self, attempts=3):
        # Some lab APIs reseed with random data and occasionally fail (VAmPI's
        # /createdb can draw a duplicate book title). Retry before giving up;
        # a test that cannot start from a clean state is reported inconclusive.
        r = self.profile["reset"]
        for _ in range(attempts):
            resp = self.call(r["method"], r["path"])
            if resp.status_code < 400:
                return
        raise RuntimeError(f"reset failed {attempts} times, last HTTP {resp.status_code}")

    def login(self, username, password):
        cfg = self.profile["login"]
        body = fill(cfg["body"], {"username": username, "password": password})
        resp = self.call(cfg["method"], cfg["path"], body=body)
        try:
            return resp.json().get(cfg["token_field"])
        except ValueError:
            return None


def evidence(method, path, actor, resp):
    body = resp.text if resp is not None else ""
    return {
        "request": f"{method} {path}",
        "actor": actor,
        "status": resp.status_code if resp is not None else None,
        "body_excerpt": body[:EXCERPT],
    }


def authorised(rule, actor, owner, identities):
    access = rule["access"]
    if actor == ANONYMOUS:
        return False
    if access == "owner":
        return actor == owner
    if access.startswith("role:"):
        return identities[actor]["role"] == access.split(":", 1)[1]
    raise ValueError(f"unknown access type {access!r}")


def run_case(target, rule, actor, owner, identities):
    """Run one actor against one rule from a reset state and return a result row."""
    target.reset()
    tokens = {name: target.login(name, spec["password"]) for name, spec in identities.items()}
    if not all(tokens.values()):
        return {"verdict": INCONCLUSIVE, "note": "a seeded identity could not log in"}

    marker = "cc-" + secrets.token_hex(6)
    values = {"marker": marker, "marker_alnum": marker.replace("-", "")}
    obj = None
    oracle = rule["oracle"]

    # Decide the object under test and create it where the rule says so.
    if "setup" in rule:
        obj = "book-" + secrets.token_hex(4)
        s = rule["setup"]
        r = target.call(s["method"], fill(s["path"], {"object": obj}),
                        tokens[owner], fill(s.get("body"), {"object": obj, **values}))
        if r.status_code >= 400:
            return {"verdict": INCONCLUSIVE, "note": f"setup failed with HTTP {r.status_code}"}
    elif rule.get("object") == "owner_username":
        obj = owner
    elif "object_user" in rule:
        obj = rule["object_user"]

    path = fill(rule["path"], {"object": obj})
    body = fill(rule.get("body"), values)
    resp = target.call(rule["method"], path, tokens.get(actor), body)
    row = {"object": obj, "evidence": [evidence(rule["method"], path, actor, resp)]}

    # Oracles: confirm what actually happened.
    if oracle["type"] == "leak":
        needle = oracle.get("marker", marker)
        succeeded = resp.ok and needle in resp.text
        row["oracle"] = f"response contains {needle!r}: {succeeded}"
    elif oracle["type"] == "login_changed":
        still_works = bool(target.login(owner, identities[owner]["password"]))
        succeeded = not still_works
        row["oracle"] = f"owner {owner} can still log in with original password: {still_works}"
    elif oracle["type"] == "object_gone":
        c = oracle["check"]
        check_path = fill(c["path"], {"object": obj})
        check = target.call(c["method"], check_path)
        succeeded = check.status_code == c["gone_status"]
        row["evidence"].append(evidence(c["method"], check_path, "checker", check))
        row["oracle"] = f"object deleted (follow-up HTTP {check.status_code}): {succeeded}"
    elif oracle["type"] == "followup_contains":
        # A follow-up request shows whether the value written by the test request
        # is now stored on the object.
        c = oracle["check"]
        check_path = fill(c["path"], {"object": obj})
        check = target.call(c["method"], check_path)
        needle = fill(c.get("marker", "{marker}"), values)
        succeeded = needle in check.text
        row["evidence"].append(evidence(c["method"], check_path, "checker", check))
        row["oracle"] = f"follow-up shows {needle!r} stored on {obj}: {succeeded}"
    else:
        raise ValueError(f"unknown oracle {oracle['type']!r}")

    if authorised(rule, actor, owner, identities):
        row["expected"] = "allow"
        row["verdict"] = ALLOWED if succeeded else OVER_RESTRICTED
    else:
        row["expected"] = "deny"
        row["verdict"] = VIOLATION if succeeded else ENFORCED
    return row


def owners_for(rule, identities):
    if rule["access"] != "owner":
        return [None]
    role = rule.get("owners", {}).get("role")
    return [n for n, s in identities.items() if role is None or s["role"] == role]


def check(base_url, profile, policy):
    target = Target(base_url, profile)
    identities = profile["identities"]
    actors = list(identities) + [ANONYMOUS]
    results = []
    for rule in policy["rules"]:
        for owner in owners_for(rule, identities):
            for actor in actors:
                try:
                    row = run_case(target, rule, actor, owner, identities)
                except (requests.RequestException, RuntimeError) as exc:
                    row = {"verdict": INCONCLUSIVE, "note": str(exc)}
                row.update({"rule": rule["id"], "category": rule["category"],
                            "description": rule["description"], "actor": actor,
                            "owner": owner})
                results.append(row)
    return results


def write_reports(results, meta, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "report.json").write_text(
        json.dumps({"meta": meta, "results": results}, indent=2) + "\n", encoding="utf-8")

    counts = {}
    for r in results:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    lines = [
        f"# Access-control report: {meta['target_name']}",
        "",
        f"- Target: `{meta['base_url']}`",
        f"- Policy: `{meta['policy']}`",
        f"- Run at (UTC): {meta['started']}",
        f"- Test cases: {len(results)}; "
        + "; ".join(f"{k}: {v}" for k, v in sorted(counts.items())),
        "",
        "## Findings",
        "",
    ]
    findings = [r for r in results if r["verdict"] == VIOLATION]
    if not findings:
        lines.append("No violations of the policy were confirmed.")
    for i, f in enumerate(findings, 1):
        ev = f["evidence"][0]
        lines += [
            f"### {i}. {f['category']}: {f['rule']}",
            "",
            f"- Policy: {f['description']}",
            f"- Caller: `{f['actor']}`" + (f"; object owner: `{f['owner']}`" if f["owner"] else ""),
            f"- Request: `{ev['request']}` returned HTTP {ev['status']}",
            f"- Confirmed by: {f['oracle']}",
            f"- Response excerpt: `{ev['body_excerpt'][:160]}`",
            "",
        ]
    lines += ["## All test cases", "",
              "| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |",
              "|---|---|---|---|---|---|---|---|"]
    for r in results:
        status = r["evidence"][0]["status"] if r.get("evidence") else ""
        lines.append(f"| {r['rule']} | {r['category']} | {r['actor']} | {r.get('owner') or ''} | "
                     f"{r.get('expected', '')} | {r['verdict']} | {status} | "
                     f"{r.get('oracle', r.get('note', ''))} |")
    (out_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return counts


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--base-url", required=True)
    p.add_argument("--target", type=Path, required=True, help="target profile YAML")
    p.add_argument("--policy", type=Path, required=True, help="access-control policy YAML")
    p.add_argument("--out", type=Path, required=True, help="directory for report.json and report.md")
    p.add_argument("--allow-remote", action="store_true",
                   help="allow a non-local target; only for systems you are authorised to test")
    args = p.parse_args()

    host = urlparse(args.base_url).hostname or ""
    if not args.allow_remote and not is_local(host):
        p.error(f"refusing to test {host!r}: not a local address. "
                "Use --allow-remote only for systems you are authorised to test.")

    profile = yaml.safe_load(args.target.read_text(encoding="utf-8"))
    policy = yaml.safe_load(args.policy.read_text(encoding="utf-8"))
    if policy.get("version") != 1:
        p.error("only policy version 1 is supported")

    meta = {"target_name": profile["name"], "base_url": args.base_url,
            "policy": str(args.policy),
            "started": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    results = check(args.base_url, profile, policy)
    counts = write_reports(results, meta, args.out)
    print(json.dumps({"base_url": args.base_url, **counts}))
    sys.exit(1 if counts.get(VIOLATION) else 0)


if __name__ == "__main__":
    main()
