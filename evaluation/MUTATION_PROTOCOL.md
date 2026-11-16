# Mutation evaluation protocol (pre-registered)

Status: committed before any mutant is generated or run. Amendments after this commit are recorded in `evidence/DEVIATIONS.md` with their reason and date.

## 1. Purpose

The earlier evaluation scored the checker against the vulnerabilities that VAmPI and crAPI already contain. Those cases were known when the policies were written. This protocol measures detection on faults that neither the policy author nor the checker's developer selects. Faults are injected mechanically into the access-control code of two applications by a fixed set of mutation operators, and the checker is run unchanged against each faulty version (a *mutant*).

Mutation analysis is the standard technique for judging how well tests detect injected faults (Jia & Harman, 2011). For access control, Martin and Xie (2007) defined a fault model and mutation operators for access-control policies, and El Kateb et al. (2013) used mutation of the enforcement code in an application to test whether its access-control policy is enforced. The operators below follow those fault models, transposed from policy rules to the enforcement checks in REST API handlers.

## 2. Applications and versions

| Application | Code mutated | Version | How a mutant is deployed |
|---|---|---|---|
| VAmPI, secured build (`vulnerable=0`) | `api_views/books.py`, `api_views/users.py`, `models/user_model.py` | commit `f16052d` | Patched copy of the source run with the pinned Python 3.11 environment (Claude's workspace) and reproduced with the pinned Docker image plus a bind-mounted patched file (Prosper's machine) |
| crAPI workshop service | `crapi/shop/views.py`, `crapi/mechanic/views.py`, `crapi/merchant/views.py`, `crapi/user/views.py`, `utils/jwt.py` | release `v1.1.6`, commit `700f03d` | Patched file bind-mounted over `/app/...` in the `crapi-workshop` container, which is then restarted |

The crAPI identity (Java) and community (Go) services are not mutated: each mutant would need a full rebuild of a compiled service. This limits the crAPI part to the workshop service's Python code and is reported as a threat to validity.

## 3. Decision points in scope

A decision point is a statement in a request handler that decides whether the caller may act on a resource. Only handlers for operations listed in the application's OpenAPI description are in scope (`specs/crapi-1.1.5-openapi.json` for crAPI; VAmPI's `openapi_specs/openapi3.yml`). Code reached only through the `vulnerable=1` branch of VAmPI is not in scope, because that branch is already faulty.

## 4. Mutation operators

Each operator is defined by a source pattern. The generator (`scripts/mutate.py`) finds every match of every pattern in the files in section 2, inside in-scope handlers, and produces one mutant per match. No match is added or removed by hand.

| ID | Fault class | Pattern (before → after) | Basis |
|---|---|---|---|
| AUTHN-SKIP | Authentication check removed | VAmPI: `if "error" in resp:` → `if False:`. crAPI: delete one `@jwt_auth_required` line | Removal of a policy enforcement point (El Kateb et al., 2013) |
| OWN-DROP | Ownership condition removed from an object lookup | `filter_by(user=user, X)` → `filter_by(X)`; `.filter(user=user)` and `.filter(mechanic__user=user)` → `.all()` | Rule condition always true (Martin & Xie, 2007) |
| OWN-CMP | Ownership comparison removed | `if user != <obj>.user:` → `if False:` | Rule condition always false on a deny rule (Martin & Xie, 2007) |
| OBJ-SRC | Object identified from the request instead of the authenticated identity | inside a handler that takes a path parameter `p`: `username=resp['sub']` → `username=p` | The defining fault of BOLA (OWASP API1:2023) |
| ROLE-DROP | Role check removed | `if user.admin:` → `if True:`; `user.role != R` → `False` | Rule condition always true (Martin & Xie, 2007) |
| ROLE-NEG | Role check inverted | `if user.admin:` → `if not user.admin:` | Change of rule effect (Martin & Xie, 2007) |
| TOKEN-TRUST | Token signature no longer verified | VAmPI `jwt.decode(...)` gains `options={"verify_signature": False}`; crAPI `utils/jwt.py`: the call that verifies the token with the identity service is replaced by acceptance of any well-formed token | Removal of the central enforcement point |

## 5. Expected outcome of each mutant (labelled before any run)

After generation, and before any mutant is run, each mutant is labelled from the code alone in `evaluation/mutants.json`, with a one-line reason. The labels are committed before the first mutant run. A mutant falls into exactly one class:

| Class | Meaning | Counts towards |
|---|---|---|
| `in-policy` | Changes an access decision on an operation tested by the policy. The label lists the expected new violations as (rule, caller, owner) | Primary mutation score |
| `exempt-operation` | Changes an access decision only on an operation the policy exempts | Secondary score; expected misses, reported as a coverage limit |
| `outside-threat-model` | Changes an access decision only for a caller the checker does not model (for example a forged token) | Reported; expected misses |
| `no-access-change` | Does not change any access decision observable through the API (equivalent mutant), or makes the handler fail for every caller | Excluded from scores; listed with the reason |

## 6. Procedure

1. Run the checker three times against each unmutated application. The union of violations found is the *reference set* for that application.
2. For each mutant: deploy it, run the checker once with the unchanged target profile and policy, and restore the original code. If any test case is inconclusive, rerun the mutant once; if it stays inconclusive, report the mutant as inconclusive.
3. Record the checker's report, the mutant ID, the source diff and the run time.

## 7. Scoring

- A mutant is **killed** if the checker reports at least one violation that is not in the reference set.
- **Mutation score** = killed `in-policy` mutants / all `in-policy` mutants. This is the primary measure.
- **Detection on all access-changing mutants** = killed / (`in-policy` + `exempt-operation` + `outside-threat-model`). This shows what a policy-driven checker cannot see.
- **Label agreement**: for each killed `in-policy` mutant, the new violations are compared with the labelled ones. New violations that were not labelled are reported individually and checked against the code; they are counted as false positives unless the check shows the label was wrong, in which case the corrected label is recorded with the reason.
- Results are reported per fault class (section 4) and per application.

## 8. Oracle ablation

The same mutant runs are scored three times, changing only the rule that turns the recorded responses into a verdict. Requests, identities and policies are identical.

| Variant | Verdict rule for a case the policy denies |
|---|---|
| A. Status code only | Violation if the response status is 2xx |
| B. Response comparison | Violation if the response status equals that of the authorised caller's request in the same rule (the owner for owner rules, the administrator for role rules) and the first 4,096 characters of the two response bodies have a similarity ratio of at least 0.9 (`difflib.SequenceMatcher`). This reproduces the approach of replay tools that compare responses across sessions; it is a reimplementation of the heuristic, not an evaluation of any particular tool |
| C. Evidence oracles | The checker's verdict (leaked marker, or change of state confirmed by a follow-up request) |

The threshold of 0.9 is fixed here and is not tuned. To support variant B, the checker records each response's status, length, SHA-256 and first 4,096 characters. Each variant is scored by the rules in section 7, and its false positives are also counted on the unmutated applications.

## 9. Use of mutants outside the evaluation

One `in-policy` mutant is used for the continuous-integration demonstration (a commit introducing it fails the pipeline; reverting it passes). That use does not affect the scores.

## 10. Optional extension: EvoMaster

If time allows, EvoMaster in black-box mode is run on the `in-policy` mutants of VAmPI. Its version, time budget, seeds and the rule for mapping its reported faults to mutants are fixed in an amendment to this protocol, committed before its first run.

## References

El Kateb, D., El Rakaiby, Y., Mouelhi, T., & Le Traon, Y. (2013). Access control enforcement testing. In *2013 8th International Workshop on Automation of Software Test (AST)* (pp. 64–70). IEEE. https://doi.org/10.1109/IWAST.2013.6595793

Jia, Y., & Harman, M. (2011). An analysis and survey of the development of mutation testing. *IEEE Transactions on Software Engineering, 37*(5), 649–678. https://doi.org/10.1109/TSE.2010.62

Martin, E., & Xie, T. (2007). A fault model and mutation testing of access control policies. In *Proceedings of the 16th International Conference on World Wide Web* (pp. 667–676). ACM. https://doi.org/10.1145/1242572.1242663
