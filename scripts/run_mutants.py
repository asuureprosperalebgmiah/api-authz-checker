"""Run the checker against every mutant (evaluation/MUTATION_PROTOCOL.md, section 6).

Docker mode (the pinned lab containers on this machine):

    python scripts/run_mutants.py evaluation/mutants-vampi.json --docker api-authz-checker-vampi-secure-1 \
        --container-root /vampi --base-url http://127.0.0.1:5001 \
        --target targets/vampi.yaml --policy policies/vampi-policy.yaml --out mutation-results/vampi

    python scripts/run_mutants.py evaluation/mutants-crapi.json --docker crapi-workshop \
        --container-root /app --base-url http://127.0.0.1:8888 \
        --target targets/crapi.yaml --policy policies/crapi-policy.yaml --out mutation-results/crapi

Local mode (VAmPI run from source, as in the earlier workspace runs):

    python scripts/run_mutants.py evaluation/mutants-vampi.json --local-vampi <VAmPI source> --port 5101 ...

For each application the unmodified code is first checked three times (the
reference runs). Then, for each mutant, the one changed line is written into a
copy of the original file, the copy is placed in the container (or source
tree), the service is restarted, the checker is run once with the unchanged
target profile and policy, and the original file is put back. A mutant run
with any inconclusive case is repeated once. Every report is saved; scoring is
done separately by scripts/score_mutants.py.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import requests
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from checker import live  # noqa: E402

REFERENCE_RUNS = 3


def sh(*cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout.strip()


def mutate_text(text, m):
    lines = text.split("\n")
    if lines[m["line"] - 1].rstrip("\r") != m["before"]:
        raise SystemExit(f"{m['id']}: line {m['line']} of {m['file']} does not match the "
                         "generated mutant; the deployed code differs from the labelled source")
    lines[m["line"] - 1] = m["after"] + ("\r" if lines[m["line"] - 1].endswith("\r") else "")
    return "\n".join(lines)


def wait_ready(base_url, container=None, timeout=240):
    """Ready when the container reports healthy (if it has a health check) and
    the gateway answers with anything other than a 5xx."""
    end = time.time() + timeout
    while time.time() < end:
        try:
            healthy = True
            if container:
                state = sh("docker", "inspect", "--format",
                           "{{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}}", container)
                healthy = state in ("healthy", "none")
            if healthy and requests.get(base_url, timeout=5).status_code < 500:
                return
        except (requests.RequestException, subprocess.CalledProcessError):
            pass
        time.sleep(2)
    raise RuntimeError(f"{base_url} did not become ready within {timeout} s")


class DockerDeploy:
    def __init__(self, container, root, base_url):
        self.container, self.root, self.base_url = container, root.rstrip("/"), base_url
        self.tmp = Path(tempfile.mkdtemp(prefix="mutants-"))
        self.originals = {}

    def original(self, rel):
        if rel not in self.originals:
            dest = self.tmp / "orig" / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            sh("docker", "cp", f"{self.container}:{self.root}/{rel}", str(dest))
            self.originals[rel] = dest
        return self.originals[rel]

    def put(self, rel, path):
        sh("docker", "cp", str(path), f"{self.container}:{self.root}/{rel}")
        sh("docker", "restart", self.container)
        wait_ready(self.base_url, self.container)

    def apply(self, m):
        orig = self.original(m["file"])
        mutated = self.tmp / "mutant" / m["file"]
        mutated.parent.mkdir(parents=True, exist_ok=True)
        mutated.write_bytes(mutate_text(orig.read_bytes().decode("utf-8"), m).encode("utf-8"))
        self.put(m["file"], mutated)

    def revert(self, m):
        self.put(m["file"], self.original(m["file"]))

    def start(self):
        wait_ready(self.base_url, self.container)

    def stop(self):
        pass


class LocalVampi:
    """VAmPI's secured build from source, on a local port."""
    def __init__(self, src, port):
        self.src, self.port = Path(src), port
        self.base_url = f"http://127.0.0.1:{port}"
        self.work = Path(tempfile.mkdtemp(prefix="vampi-")) / "vampi"
        shutil.copytree(self.src, self.work, ignore=shutil.ignore_patterns(".git", "database.db"))
        self.proc = None

    def start(self):
        env = {**os.environ, "vulnerable": "0"}
        # Run app.py as the main module, as VAmPI's Dockerfile does, but on this port.
        code = ("import sys, runpy; sys.path.insert(0, '.'); import config; run = config.vuln_app.run; "
                f"config.vuln_app.run = lambda **k: run(host='127.0.0.1', port={self.port}, debug=False); "
                "runpy.run_path('app.py', run_name='__main__')")
        self.proc = subprocess.Popen([sys.executable, "-c", code], cwd=self.work, env=env,
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        wait_ready(self.base_url, timeout=60)

    def stop(self):
        if self.proc:
            self.proc.terminate()
            self.proc.wait(timeout=20)
            self.proc = None

    def apply(self, m):
        self.stop()
        f = self.work / m["file"]
        f.write_text(mutate_text((self.src / m["file"]).read_text(), m))
        self.start()

    def revert(self, m):
        self.stop()
        shutil.copy(self.src / m["file"], self.work / m["file"])
        self.start()


def run_once(base_url, profile, policy, out_dir, label):
    start = time.perf_counter()
    results = live.check(base_url, profile, policy)
    seconds = round(time.perf_counter() - start, 2)
    live.write_reports(results, {"target_name": profile["name"], "base_url": base_url,
                                 "policy": "", "started": label}, out_dir)
    inconclusive = sum(r["verdict"] == live.INCONCLUSIVE for r in results)
    return seconds, inconclusive


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mutants", type=Path)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--docker", help="container name")
    g.add_argument("--local-vampi", help="VAmPI source directory")
    p.add_argument("--container-root")
    p.add_argument("--port", type=int, default=5101)
    p.add_argument("--base-url")
    p.add_argument("--target", type=Path, required=True)
    p.add_argument("--policy", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--only", nargs="*", help="run only these mutant IDs")
    a = p.parse_args()

    mutants = json.loads(a.mutants.read_text(encoding="utf-8"))["mutants"]
    if a.only:
        mutants = [m for m in mutants if m["id"] in a.only]
    profile = yaml.safe_load(a.target.read_text(encoding="utf-8"))
    policy = yaml.safe_load(a.policy.read_text(encoding="utf-8"))
    if a.docker:
        deploy = DockerDeploy(a.docker, a.container_root, a.base_url)
    else:
        deploy = LocalVampi(a.local_vampi, a.port)
    base_url = deploy.base_url
    a.out.mkdir(parents=True, exist_ok=True)
    log = {"mutants_file": str(a.mutants), "base_url": base_url, "reference": [], "mutants": []}

    deploy.start()
    try:
        if not a.only:
            for i in range(1, REFERENCE_RUNS + 1):
                s, inc = run_once(base_url, profile, policy, a.out / f"reference-run{i}", f"reference {i}")
                log["reference"].append({"run": i, "seconds": s, "inconclusive": inc})
                print(f"reference run {i}: {s} s, {inc} inconclusive", flush=True)
        for m in mutants:
            deploy.apply(m)
            try:
                s, inc = run_once(base_url, profile, policy, a.out / m["id"], m["id"])
                attempts = 1
                if inc:
                    s, inc = run_once(base_url, profile, policy, a.out / m["id"], m["id"] + " retry")
                    attempts = 2
            finally:
                deploy.revert(m)
            log["mutants"].append({"id": m["id"], "seconds": s, "inconclusive": inc, "attempts": attempts})
            print(f"{m['id']}: {s} s, {inc} inconclusive, {attempts} attempt(s)", flush=True)
            (a.out / "runs.json").write_text(json.dumps(log, indent=2) + "\n", encoding="utf-8")
    finally:
        deploy.stop()
    (a.out / "runs.json").write_text(json.dumps(log, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
