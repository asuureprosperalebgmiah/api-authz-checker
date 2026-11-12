# Ground truth for VAmPI

Source: VAmPI commit `f16052dce83f05847133ec98f01c5193a41de7d8` (7 April 2026), https://github.com/erev0s/VAmPI.
Each expected outcome below is read from VAmPI's source code, not from the checker's output, so the checker can be scored against it.

| Rule | Category | Vulnerable build (`vulnerable=1`) | Secured build (`vulnerable=0`) | Source |
|---|---|---|---|---|
| book-read-owner-only | BOLA | Vulnerable: any logged-in user reads any book's secret | Enforced: lookup is filtered by the caller's own books (HTTP 404 for others) | `api_views/books.py` lines 45–75, branch at line 50 |
| password-change-self-only | BOLA | Vulnerable: the password of the user named in the URL is changed | Enforced, but the response is misleading: the caller's **own** password is changed and HTTP 204 is returned, the same code as in the vulnerable build | `api_views/users.py` lines 179–203, branch at line 186 |
| email-change-self-only | BOLA | Enforced, but the response is misleading: the caller's **own** email is changed and HTTP 204 is returned whatever username is in the URL | Enforced, with the same behaviour and the same HTTP 204 | `api_views/users.py` lines 132–175; the account is taken from the caller's token at line 142 in both builds |
| user-delete-admin-only | BFLA | Enforced: non-admins get HTTP 401 | Enforced: same code path | `api_views/users.py` lines 206–222, check at line 212 |
| debug-endpoint-admin-only | BFLA | Vulnerable: no authentication or role check; every user's password is returned | Vulnerable: same code path (VAmPI's `app.py` notes some functions stay vulnerable when `vulnerable=0`) | `api_views/users.py` line 24; `openapi_specs/openapi3.yml` line 88 |

## Expected violations per run

The expected violations do not change when the email rule is added (2026-11-12, Day 2), because that rule is enforced in both builds. The checker tests every rule as each identity (`name1`, `name2`, `admin`) and as an anonymous caller. For owner rules, each user takes a turn as owner.

| Build | Expected violations | Which |
|---|---|---|
| Vulnerable | 11 | book read: 4 (name1↔name2 both ways, admin on each user's book); password change: 4 (same pairs); debug endpoint: 3 (name1, name2, anonymous) |
| Secured | 3 | debug endpoint: 3 (name1, name2, anonymous) |

## Negative controls

`user-delete-admin-only` and `email-change-self-only` are enforced in both builds. The checker must report 0 violations for them, and must record the authorised calls (the admin's deletion; each owner changing their own email) as `allowed`, which confirms the oracles can see a successful change.

## Known lab defect

`/createdb` seeds each user with a book titled `bookTitle` plus a random number below 100 (`models/user_model.py` lines 86–87), and book titles must be unique (`models/books_model.py` line 9). Two users occasionally draw the same number and the reset fails with HTTP 500. The checker retries the reset up to 3 times, and a test that still cannot reset is reported `inconclusive`, never as a pass or a violation.
