# Demonstration service for the CI gate

`demo/vampi/` is a copy of VAmPI (https://github.com/erev0s/VAmPI, MIT licence,
see `demo/vampi/LICENSE`) at commit `f16052dce83f05847133ec98f01c5193a41de7d8`,
the same commit used in the evaluation. It stands in for "your API" so that the
workflow in `.github/workflows/access-control.yml` has a service to build and test.

The workflow runs VAmPI in secured mode (`vulnerable=0`) from the commit being
built, so each build shows the effect of one code change on the checker's verdict.

On `main`:

1. The unmodified secured build exposes `GET /users/v1/_debug`, which lists every
   account with its password, to any caller. The checker reports three violations
   of `debug-endpoint-admin-only` and the build fails.
2. Restricting `_debug` to administrators removes them, and the build passes.

Pull requests, each introducing one access-control fault that the policy tests
(the in-policy VAmPI mutants of the evaluation, `evaluation/mutants-vampi.json`).
Each one fails the build; none is meant to be merged.

| Branch | Fault (mutant) | Expected violations |
|---|---|---|
| `feature/user-email-update` | email update takes the account from the URL (`vampi-08`, OBJ-SRC) | 4 |
| `refactor/book-lookup` | book lookup no longer filters by owner (`vampi-05`, OWN-DROP) | 4 |
| `refactor/password-update` | password update takes the account from the URL (`vampi-10`, OBJ-SRC) | 4 |
| `refactor/user-delete-check` | administrator check in user deletion removed (`vampi-13`, ROLE-DROP) | 2 |
| `fix/user-delete-permission` | administrator check in user deletion inverted (`vampi-14`, ROLE-NEG) | 2, and the administrator's own call over-restricted |

In the two OBJ-SRC cases the API answers with the same success status as before
the change, so a gate that judged by the status code would pass them; the
checker's follow-up requests see the other user's changed account instead. In the
OWN-DROP case the response contains the other user's secret.

`demo/momo/` is a second, synthetic API for a Ghanaian scenario: a mobile money
wallet with ten planted access-control flaws (see `demo/momo/README.md`). The
workflow's `momo` job checks it on every build.

For a live walkthrough in GitHub Codespaces, see `demo/LIVE-DEMO.md`.
