# Mutation results

Killed / labelled mutants per class and oracle variant (protocol sections 7 and 8).

| Class | A. status code only | B. response comparison | C. evidence oracles |
|---|---|---|---|
| in-policy | 3 / 5 | 1 / 5 | 5 / 5 |
| exempt-operation | – | – | – |
| untested-object | 0 / 1 | 1 / 1 | 0 / 1 |
| outside-threat-model | 0 / 1 | 0 / 1 | 0 / 1 |
| no-access-change | 0 / 8 | 1 / 8 | 0 / 8 |

In-policy mutants by operator:

| Operator | A | B | C |
|---|---|---|---|
| OBJ-SRC | 0 / 2 | 0 / 2 | 2 / 2 |
| OWN-DROP | 1 / 1 | 0 / 1 | 1 / 1 |
| ROLE-DROP | 1 / 1 | 1 / 1 | 1 / 1 |
| ROLE-NEG | 1 / 1 | 0 / 1 | 1 / 1 |

New violations that no label predicts (false positives unless a check of the code shows the label was wrong), and mutants affected:

- A. status code only: 0 cases in 0 mutants
- B. response comparison: 6 cases in 2 mutants (vampi-04, vampi-12)
- C. evidence oracles: 0 cases in 0 mutants

Reference sets (union over the reference runs of the unmodified application):

- evaluation/mutants-vampi.json, variant A: 3 runs, 11 violations
- evaluation/mutants-vampi.json, variant B: 3 runs, 11 violations
- evaluation/mutants-vampi.json, variant C: 3 runs, 3 violations
