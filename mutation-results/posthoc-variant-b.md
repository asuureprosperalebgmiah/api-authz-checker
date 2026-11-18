# Post-hoc sensitivity analysis of variant B (not pre-registered)

B1 masks per-case values (markers, object names, e-mail addresses, UUIDs, tokens, times, numbers) before the similarity comparison. B2 also compares only when the authorised caller's request succeeded. Threshold 0.9 as in the protocol.

| Variant | In-policy mutants killed | Unlabelled new violations | Mutants with them | Reference-set size |
|---|---|---|---|---|
| B1 | 6 / 9 | 19 | vampi-04, vampi-12, crapi-07, crapi-09, crapi-13 | mutants-vampi.json: 11; mutants-crapi.json: 27 |
| B2 | 6 / 9 | 0 | – | mutants-vampi.json: 11; mutants-crapi.json: 23 |

| Operator | B1 | B2 |
|---|---|---|
| AUTHN-SKIP | 2 / 2 | 2 / 2 |
| OBJ-SRC | 0 / 2 | 0 / 2 |
| OWN-CMP | 2 / 2 | 2 / 2 |
| OWN-DROP | 1 / 1 | 1 / 1 |
| ROLE-DROP | 1 / 1 | 1 / 1 |
| ROLE-NEG | 0 / 1 | 0 / 1 |
