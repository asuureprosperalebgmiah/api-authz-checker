# API Authorisation Checker

Capstone project: **Design and Implementation of an Automated API Access Control Vulnerability Detection Tool**.

The checker tests a REST API against a written access-control policy. It sends each request as several identities and as an anonymous caller, and reports Broken Object Level Authorisation (BOLA) and Broken Function Level Authorisation (BFLA) violations with the evidence for each one. A violation is confirmed by an oracle (leaked data in the response, or a change of state checked by a follow-up request), never by the status code alone.

**Authorised use only.** The checker refuses any target that is not on this machine unless `--allow-remote` is given. Use that flag only for systems you are authorised to test.

> **Terminology.** Files written during the evaluation say "pre-registered". In the report this is called *pre-committed*: the file was committed to version control before the first run it governs, as the commit times show. The files are left as written because they are part of the dated record.

> **crAPI version.** All crAPI runs used OWASP crAPI release `v1.1.6`, commit `700f03d`. Some files say "1.1.5" (`specs/crapi-1.1.5-openapi.json` and the header comments of `policies/crapi-policy.yaml` and `evaluation/crapi.yaml`) because the `VERSION` file in that commit still reads 1.1.5. The spec file is byte-for-byte identical to `openapi-spec/crapi-openapi-spec.json` at `700f03d` (SHA-256 `9dc66ecfb21556b454d9b71be32753abb43d13f6fd2e39a414d583ffdd66bceb`). It was committed under this name with the crAPI policy in `8cb05d8`, before the first run, and is left unchanged. `evidence/ENVIRONMENT.md` records the same.

## Run against the VAmPI lab

```text
pip install -r requirements.txt
docker compose up -d                                   # secured build on 5001, vulnerable on 5002
python -m checker.live --base-url http://127.0.0.1:5002 --target targets/vampi.yaml --policy policies/vampi-policy.yaml --out out/vulnerable
python -m checker.live --base-url http://127.0.0.1:5001 --target targets/vampi.yaml --policy policies/vampi-policy.yaml --out out/secured
python scripts/score.py evidence/ground_truth.json vulnerable out/vulnerable/report.json
python scripts/score.py evidence/ground_truth.json secured out/secured/report.json
```

The checker exits with code 1 when it confirms a violation, so it can fail a CI build.

Check that the policy accounts for every documented operation, and run the full evaluation (coverage, 5 runs per build, scoring, status-only baseline, timing):

```text
python -m checker.coverage --openapi http://127.0.0.1:5002/openapi.json --policy policies/vampi-policy.yaml --out out/coverage
python scripts/evaluate.py evaluation/vampi.yaml --runs 5 --out results
```

## Run against OWASP crAPI

crAPI has no reset endpoint, so the checker creates two new user accounts for every rule and new objects for every test case. Start crAPI locally (its `deploy/docker` folder, `LISTEN_IP=127.0.0.1`), with MailHog on port 8025, then:

```text
python -m checker.coverage --openapi specs/crapi-1.1.5-openapi.json --policy policies/crapi-policy.yaml --out out/crapi-coverage
python -m checker.live --base-url http://127.0.0.1:8888 --target targets/crapi.yaml --policy policies/crapi-policy.yaml --out out/crapi
python scripts/evaluate.py evaluation/crapi.yaml --runs 5 --out results-crapi
```

## Continuous integration

`.github/workflows/access-control.yml` runs on every push to `main` and every pull
request. It starts the demonstration service in `demo/vampi/` from the commit being
built, runs the coverage check and then the checker, and fails the build if the
checker confirms a violation (exit code 1). The Markdown report is shown on the
run's summary page and the JSON and Markdown reports are kept as a build artifact.
`demo/README.md` lists the commits that produce the failing and passing builds.

To use the gate on another API, replace the "Start the API under test" step with
the commands that start your service locally, and point `--target` and `--policy`
at your own profile and policy.

## Mutation evaluation

Faults are injected into the access-control code of VAmPI's secured build and crAPI's workshop service by fixed operators, and the checker is run against each faulty version (see `evaluation/MUTATION_PROTOCOL.md`). The mutants and their expected outcomes are in `evaluation/mutants-*.json`.

```text
python scripts/mutate.py vampi <VAmPI source> --out evaluation/mutants-vampi.json
python scripts/run_mutants.py evaluation/mutants-vampi.json --docker <VAmPI secured container> --container-root /vampi --base-url http://127.0.0.1:5001 --target targets/vampi.yaml --policy policies/vampi-policy.yaml --out mutation-results/vampi
python scripts/run_mutants.py evaluation/mutants-crapi.json --docker crapi-workshop --container-root /app --base-url http://127.0.0.1:8888 --target targets/crapi.yaml --policy policies/crapi-policy.yaml --out mutation-results/crapi
python scripts/score_mutants.py evaluation/mutants-vampi.json mutation-results/vampi evaluation/mutants-crapi.json mutation-results/crapi --out mutation-results
```

## Files

| Path | Purpose |
|---|---|
| `checker/live.py` | The checker |
| `checker/coverage.py` | Compares the policy with the API's OpenAPI description |
| `scripts/evaluate.py`, `evaluation/vampi.yaml` | One-command evaluation; writes `results/evaluation.csv` and `results/summary.json` |
| `checker/offline.py` | Day 1 offline check of the policy-comparison logic (synthetic inputs) |
| `targets/crapi.yaml`, `policies/crapi-policy.yaml`, `specs/crapi-1.1.5-openapi.json` | crAPI target profile, pre-registered policy and the OpenAPI description it was written from |
| `targets/vampi.yaml` | How to reset, log in to, and identify users of the target |
| `policies/vampi-policy.yaml` | The intended access-control policy |
| `scripts/score.py` | Scores a report against the ground truth |
| `evidence/GROUND_TRUTH.md` | Expected outcomes, read from VAmPI's source code |
| `evidence/INDEX.md` | Every acceptance check, its evidence file and its result |
