# Mutation results

Killed / labelled mutants per class and oracle variant (protocol sections 7 and 8).

| Class | A. status code only | B. response comparison | C. evidence oracles |
|---|---|---|---|
| in-policy | 7 / 9 | 3 / 9 | 9 / 9 |
| exempt-operation | 0 / 6 | 0 / 6 | 0 / 6 |
| untested-object | 0 / 1 | 1 / 1 | 0 / 1 |
| outside-threat-model | 0 / 2 | 0 / 2 | 0 / 2 |
| no-access-change | 0 / 14 | 4 / 14 | 0 / 14 |

In-policy mutants by operator:

| Operator | A | B | C |
|---|---|---|---|
| AUTHN-SKIP | 2 / 2 | 2 / 2 | 2 / 2 |
| OBJ-SRC | 0 / 2 | 0 / 2 | 2 / 2 |
| OWN-CMP | 2 / 2 | 0 / 2 | 2 / 2 |
| OWN-DROP | 1 / 1 | 0 / 1 | 1 / 1 |
| ROLE-DROP | 1 / 1 | 1 / 1 | 1 / 1 |
| ROLE-NEG | 1 / 1 | 0 / 1 | 1 / 1 |

New violations that no label predicts (false positives unless a check of the code shows the label was wrong), and mutants affected:

- A. status code only: 0 cases in 0 mutants
- B. response comparison: 21 cases in 5 mutants (vampi-04, vampi-12, crapi-07, crapi-09, crapi-13)
- C. evidence oracles: 0 cases in 0 mutants

Reference sets (union over the reference runs of the unmodified application):

- evaluation/mutants-vampi.json, variant A: 3 runs, 11 violations
- evaluation/mutants-vampi.json, variant B: 3 runs, 11 violations
- evaluation/mutants-vampi.json, variant C: 3 runs, 3 violations
- evaluation/mutants-crapi.json, variant A: 3 runs, 25 violations
- evaluation/mutants-crapi.json, variant B: 3 runs, 19 violations
- evaluation/mutants-crapi.json, variant C: 3 runs, 22 violations
