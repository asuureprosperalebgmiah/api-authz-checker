from pathlib import Path
import csv, hashlib, json, sys
from collections import Counter, defaultdict
p=Path(__file__).resolve().parent
def read(name): return json.loads((p/name).read_text(encoding="utf-8"))
def require(ok,message):
    if not ok: raise SystemExit("FAIL: "+message)
manifest=read("pack-sha256.json")
require(set(manifest)=={f.name for f in p.iterdir() if f.is_file()}-{"pack-sha256.json"},"file inventory")
for f,h in manifest.items():
    require(hashlib.sha256((p/f).read_bytes()).hexdigest()==h,"checksum "+f)
expected=set(read("expected-violations.json"))
records=defaultdict(list)
with (p/"case-verdicts.csv").open(newline="",encoding="utf-8") as f:
    for r in csv.DictReader(f):
        require(r["verdict"] in {"allowed","enforced","over_restricted","violation","inconclusive"},"verdict type")
        records[int(r["run"])].append(r)
require(set(records)==set(range(1,6)),"run inventory")
actual=[]
for n,rows in sorted(records.items()):
    counts=Counter(r["verdict"] for r in rows)
    found={r["case_id"] for r in rows if r["verdict"]=="violation"}
    actual.append(dict(run=n,cases=len(rows),expected_violations=len(expected),tp=len(found&expected),
        fp=len(found-expected),fn=len(expected-found),**{k:counts[k] for k in
        ("allowed","enforced","over_restricted","violation","inconclusive")}))
require(actual==read("published-counts.json"),"computed scores differ from recorded closeout")
for r in actual: print(f'Run {r["run"]}: {r["cases"]} cases | TP {r["tp"]} / FP {r["fp"]} / FN {r["fn"]} | allowed {r["allowed"]} / enforced {r["enforced"]} / over-restricted {r["over_restricted"]} / violation {r["violation"]} / inconclusive {r["inconclusive"]}')
print("PASS: reproduced the archived verdict counts and evidence-oracle scores across five runs.")
