# API Authorisation Checker

Capstone project: **Design and Implementation of an Automated API Access Control Vulnerability Detection Tool**.

The checker tests a REST API against a written access-control policy. It sends each request as several identities and as an anonymous caller, and reports Broken Object Level Authorisation (BOLA) and Broken Function Level Authorisation (BFLA) violations with the evidence for each one. A violation is confirmed by an oracle (leaked data in the response, or a change of state checked by a follow-up request), never by the status code alone.

**Authorised use only.** The checker refuses any target that is not on this machine unless `--allow-remote` is given. Use that flag only for systems you are authorised to test.

## Run against the VAmPI lab

```text
pip install -r requirements.txt
docker compose up -d                                   # secured build on 5001, vulnerable on 5002
python -m checker.live --base-url http://localhost:5002 --target targets/vampi.yaml --policy policies/vampi-policy.yaml --out out/vulnerable
python -m checker.live --base-url http://localhost:5001 --target targets/vampi.yaml --policy policies/vampi-policy.yaml --out out/secured
python scripts/score.py evidence/ground_truth.json vulnerable out/vulnerable/report.json
python scripts/score.py evidence/ground_truth.json secured out/secured/report.json
```

The checker exits with code 1 when it confirms a violation, so it can fail a CI build.

## Files

| Path | Purpose |
|---|---|
| `checker/live.py` | The checker |
| `checker/offline.py` | Day 1 offline check of the policy-comparison logic (synthetic inputs) |
| `targets/vampi.yaml` | How to reset, log in to, and identify users of the target |
| `policies/vampi-policy.yaml` | The intended access-control policy |
| `scripts/score.py` | Scores a report against the ground truth |
| `evidence/GROUND_TRUTH.md` | Expected outcomes, read from VAmPI's source code |
| `evidence/INDEX.md` | Every acceptance check, its evidence file and its result |
