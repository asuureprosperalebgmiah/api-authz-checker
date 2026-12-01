"""Test a REST API against a declared access-control policy.

For every rule, the checker sends the same request as each identity (and as an
unauthenticated caller), then decides whether the API's behaviour matches the
policy. A violation is recorded only when an oracle confirms it: leaked data in
the response, or a change of state checked by a separate request. Status codes
are recorded as evidence but never decide a verdict on their own.

Two kinds of target are supported:
  * targets with a reset endpoint (VAmPI): the lab is reset before every test
    case and the seeded identities log in again;
  * targets without one (crAPI): fresh user accounts are created for every rule
    by the target profile's `provision` steps, and every test case creates its
    own objects, so no test depends on state left by another.

Authorised use only: by default the checker refuses any target that is not on
this machine (localhost, 127.0.0.1, ::1).
"""

import argparse
import datetime as dt
import hashlib
import ipaddress
import json
import quopri
import re
import secrets
import socket
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

import requests
import yaml

ANONYMOUS = "anonymous"
EXCERPT = 300
# Bytes sent as the content of an uploaded file (an MP4 file-type header).
UPLOAD_BYTES = bytes.fromhex("000000186674797069736f6d")

# Verdicts
VIOLATION = "violation"          # unauthorised caller succeeded (vulnerability)
ENFORCED = "enforced"            # unauthorised caller was stopped
ALLOWED = "allowed"              # authorised caller succeeded
OVER_RESTRICTED = "over-restricted"  # authorised caller was stopped
INCONCLUSIVE = "inconclusive"    # setup or check failed; no claim either way


class SetupError(RuntimeError):
    """A step needed before the test could not be completed."""


def is_local(host):
    try:
        addresses = {info[4][0] for info in socket.getaddrinfo(host, None)}
    except socket.gaierror:
        return False
    return all(ipaddress.ip_address(a.split("%")[0]).is_loopback for a in addresses)


def fill(template, values):
    """Substitute {name} placeholders in strings, dicts and lists.

    A string that is exactly one placeholder takes the value's own type, so
    "{marker_int}" becomes an integer in a JSON body.
    """
    if isinstance(template, str):
        whole = re.fullmatch(r"\{(\w+)\}", template)
        if whole and whole.group(1) in values:
            return values[whole.group(1)]
        out = template
        for key, value in values.items():
            out = out.replace("{" + key + "}", str(value))
        return out
    if isinstance(template, dict):
        return {k: fill(v, values) for k, v in template.items()}
    if isinstance(template, list):
        return [fill(v, values) for v in template]
    return template


def json_path(data, path):
    """Follow a dotted path such as 'response.id' or '0.uuid' into parsed JSON."""
    for part in str(path).split("."):
        data = data[int(part)] if isinstance(data, list) else data[part]
    return data


def mail_text(resp):
    """Decoded text of the newest message in a MailHog search result."""
    items = resp.json().get("items") or []
    if not items:
        return ""
    raw = items[0]["Raw"]["Data"]
    body = raw.split("\r\n\r\n", 1)[-1]
    text = quopri.decodestring(body.encode()).decode("utf-8", "replace")
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text))


class Target:
    def __init__(self, base_url, profile):
        self.base = base_url.rstrip("/")
        self.profile = profile
        self.http = requests.Session()
        self.mail_base = profile.get("mail_base", "").rstrip("/")

    def call(self, method, path, token=None, body=None, upload=None):
        headers = {}
        if token:
            login = self.profile["login"]
            headers[login["header"]] = f'{login["scheme"]} {token}'.strip()
        url = path if re.match(r"https?://", path) else self.base + path
        if upload:
            files = {upload["field"]: (upload["filename"], UPLOAD_BYTES,
                                       upload.get("content_type", "application/octet-stream"))}
            return self.http.request(method, url, files=files, headers=headers, timeout=30)
        return self.http.request(method, url, json=body, headers=headers, timeout=30)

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

    def login(self, ident):
        cfg = self.profile["login"]
        resp = self.call(cfg["method"], cfg["path"], body=fill(cfg["body"], ident))
        try:
            return resp.json().get(cfg["token_field"])
        except ValueError:
            return None

    def step(self, spec, values, token=None):
        """Run one setup or provisioning step and return the values it captures.

        A step fails (SetupError) on an HTTP error or a missing capture. Steps
        with `retry` are repeated once a second, for values that arrive late
        (for example an email delivered to MailHog).
        """
        values = {**values, "mail_base": self.mail_base}
        path = fill(spec.get("url") or spec["path"], values)
        body = fill(spec.get("body"), values)
        upload = fill(spec.get("upload"), values)
        use_token = token if spec.get("auth", True) else None
        attempts = int(spec.get("retry", 1))
        for attempt in range(attempts):
            resp = self.call(spec["method"], path, use_token, body, upload)
            if resp.status_code >= 400:
                raise SetupError(f"{spec['method']} {path} returned HTTP {resp.status_code}")
            try:
                return capture(spec.get("capture", {}), resp)
            except (KeyError, IndexError, TypeError, ValueError, AttributeError):
                if attempt + 1 < attempts:
                    time.sleep(1)
        raise SetupError(f"{spec['method']} {path}: expected value not found in the response")


def capture(spec, resp):
    out = {}
    for name, how in spec.items():
        if "json" in how:
            out[name] = json_path(resp.json(), how["json"])
        else:
            text = mail_text(resp) if how.get("source") == "mailhog" else resp.text
            out[name] = re.search(how["regex"], text).group(1)
    return out


def evidence(method, path, actor, resp):
    body = resp.text if resp is not None else ""
    return {
        "request": f"{method} {path}",
        "actor": actor,
        "status": resp.status_code if resp is not None else None,
        "body_excerpt": body[:EXCERPT],
        # Recorded for the response-comparison variant of the oracle ablation
        # (evaluation/MUTATION_PROTOCOL.md, section 8); never used for verdicts.
        "body_length": len(body),
        "body_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
        "body_head": body[:4096],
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


def new_identity(name, spec):
    """Values for an account the checker creates itself (targets without reset)."""
    tag = secrets.token_hex(4)
    return {"username": f"cc{tag}", "name": f"cc{tag}", "email": f"cc{tag}@example.com",
            "number": str(7000000000 + secrets.randbelow(999999999)),
            "password": f"Cc!{tag}9x", **{k: v for k, v in spec.items() if k != "fresh"}}


def prepare(target, identities):
    """Make every identity ready to call the API; return (values, tokens) per identity.

    Static identities log in with their profile credentials. Fresh identities
    are created by the target's provision steps, which may capture further
    values (for example the ID of the account's vehicle).
    """
    values, tokens = {}, {}
    for name, spec in identities.items():
        if spec.get("fresh"):
            ident = new_identity(name, spec)
            for st in target.profile.get("provision", []):
                if st == "login":
                    tokens[name] = target.login(ident)
                    if not tokens[name]:
                        raise SetupError(f"new account {name} could not log in")
                else:
                    ident.update(target.step(st, ident, tokens.get(name)))
        else:
            ident = {"username": name, **spec}
            tokens[name] = target.login(ident)
            if not tokens[name]:
                raise SetupError(f"identity {name} could not log in")
        values[name] = ident
    return values, tokens


def followup(target, c, values, tokens, owner):
    who = c.get("as", ANONYMOUS)
    who = owner if who == "owner" else who
    path = fill(c["path"], values)
    resp = target.call(c["method"], path, tokens.get(who), fill(c.get("body"), values))
    return path, who, resp


def run_case(target, rule, actor, owner, identities, state):
    """Run one actor against one rule and return a result row."""
    if "reset" in target.profile:
        target.reset()
        state["values"], state["tokens"] = prepare(target, identities)
    idv, tokens = state["values"], state["tokens"]

    marker = "cc-" + secrets.token_hex(6)
    values = {"marker": marker, "marker_alnum": marker.replace("-", ""),
              "marker_int": 11 + secrets.randbelow(89)}
    setup_owner = owner or rule.get("object_owner")
    if setup_owner:
        values.update({f"owner_{k}": v for k, v in idv[setup_owner].items()})
    oracle = rule["oracle"]

    # Decide the object under test and create it where the rule says so.
    obj = None
    if "setup" in rule:
        steps = rule["setup"] if isinstance(rule["setup"], list) else [rule["setup"]]
        values["object"] = "book-" + secrets.token_hex(4)   # default name for a new object
        try:
            for st in steps:
                values.update(target.step(st, values, tokens[setup_owner]))
        except SetupError as exc:
            return {"verdict": INCONCLUSIVE, "note": f"setup failed: {exc}"}
        obj = values["object"]
    elif rule.get("object") == "owner_username":
        obj = owner
    elif "object" in rule:
        obj = fill(rule["object"], values)
    elif "object_user" in rule:
        obj = rule["object_user"]
    values["object"] = obj

    pre = None
    if oracle["type"] == "followup_lacks":
        # The value must be visible before the test request; otherwise its
        # absence afterwards would prove nothing.
        needle = fill(oracle["check"].get("marker", "{marker}"), values)
        p, who, pre = followup(target, oracle["check"], values, tokens, setup_owner)
        if needle not in pre.text:
            return {"object": obj, "evidence": [evidence(oracle["check"]["method"], p, who, pre)],
                    "verdict": INCONCLUSIVE,
                    "note": f"before the test, the follow-up did not show {needle!r}"}

    path = fill(rule["path"], values)
    body = fill(rule.get("body"), values)
    resp = target.call(rule["method"], path, tokens.get(actor), body)
    row = {"object": obj, "evidence": [evidence(rule["method"], path, actor, resp)]}

    # Oracles: confirm what actually happened.
    if oracle["type"] == "leak":
        needle = fill(oracle.get("marker", "{marker}"), values)
        succeeded = resp.ok and needle in resp.text
        row["oracle"] = f"response contains {needle!r}: {succeeded}"
    elif oracle["type"] == "login_changed":
        still_works = bool(target.login(idv[owner]))
        succeeded = not still_works
        row["oracle"] = f"owner {owner} can still log in with original password: {still_works}"
    elif oracle["type"] == "object_gone":
        c = oracle["check"]
        check_path = fill(c["path"], values)
        check = target.call(c["method"], check_path)
        succeeded = check.status_code == c["gone_status"]
        row["evidence"].append(evidence(c["method"], check_path, "checker", check))
        row["oracle"] = f"object deleted (follow-up HTTP {check.status_code}): {succeeded}"
    elif oracle["type"] == "followup_contains":
        # A follow-up request shows whether the value written by the test request
        # is now stored on the object.
        needle = fill(oracle["check"].get("marker", "{marker}"), values)
        p, who, check = followup(target, oracle["check"], values, tokens, setup_owner)
        succeeded = needle in check.text
        row["evidence"].append(evidence(oracle["check"]["method"], p, who, check))
        row["oracle"] = f"follow-up shows {needle!r} stored on {obj}: {succeeded}"
    elif oracle["type"] == "followup_lacks":
        # The object was visible to its owner before the test; it is gone if
        # the same follow-up no longer shows it.
        p, who, check = followup(target, oracle["check"], values, tokens, setup_owner)
        succeeded = needle not in check.text
        row["evidence"].append(evidence(oracle["check"]["method"], p, who, check))
        row["oracle"] = f"follow-up no longer shows {needle!r}: {succeeded}"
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
        state = {}
        error = None
        if "reset" not in profile:
            # No reset endpoint: new accounts for every rule, so rules are independent.
            try:
                state["values"], state["tokens"] = prepare(target, identities)
            except (requests.RequestException, SetupError) as exc:
                error = f"provisioning failed: {exc}"
        for owner in owners_for(rule, identities):
            for actor in actors:
                if error:
                    row = {"verdict": INCONCLUSIVE, "note": error}
                else:
                    try:
                        row = run_case(target, rule, actor, owner, identities, state)
                    except (requests.RequestException, RuntimeError) as exc:
                        row = {"verdict": INCONCLUSIVE, "note": str(exc)}
                row.update({"rule": rule["id"], "category": rule["category"],
                            "description": rule["description"], "actor": actor,
                            "owner": owner or rule.get("object_owner")})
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
        test_ev = next(e for e in f["evidence"] if e["actor"] == f["actor"])
        lines += [
            f"### {i}. {f['category']}: {f['rule']}",
            "",
            f"- Policy: {f['description']}",
            f"- Caller: `{f['actor']}`" + (f"; object owner: `{f['owner']}`" if f["owner"] else ""),
            f"- Request: `{test_ev['request']}` returned HTTP {test_ev['status']}",
            f"- Confirmed by: {f['oracle']}",
            "- Response excerpt: " + (f"`{test_ev['body_excerpt'][:160]}`" if test_ev["body_excerpt"].strip() else "(empty body)"),
            "",
        ]
    lines += ["## All test cases", "",
              "| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |",
              "|---|---|---|---|---|---|---|---|"]
    for r in results:
        test_ev = next((e for e in r.get("evidence", []) if e["actor"] == r["actor"]), None)
        status = test_ev["status"] if test_ev else ""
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

    profile = yaml.safe_load(args.target.read_text(encoding="utf-8"))
    hosts = [urlparse(args.base_url).hostname or ""]
    if profile.get("mail_base"):
        hosts.append(urlparse(profile["mail_base"]).hostname or "")
    for host in hosts:
        if not args.allow_remote and not is_local(host):
            p.error(f"refusing to test {host!r}: not a local address. "
                    "Use --allow-remote only for systems you are authorised to test.")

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
