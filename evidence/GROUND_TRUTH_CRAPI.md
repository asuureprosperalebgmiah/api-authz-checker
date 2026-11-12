# Ground truth for crAPI

Source: OWASP crAPI release tag `v1.1.6`, commit `700f03d` (22 September 2025), https://github.com/OWASP/crAPI. This is the commit of the main-branch archive used for the deployment (its `VERSION` file reads 1.1.5), and the release from which the `latest` Docker images are built (`.github/workflows/pr-build.yml`, tag builds set `TAG_LATEST=latest`).

The ground truth was derived after the policy was committed (commit `8cb05d8`, 2026-11-12T18:15:29Z) and before the checker was first run against crAPI. Each expected outcome is read from the source code, not from the checker's output. Three of the rules correspond to challenges documented in `docs/challenges.md` (challenges 1, 2 and 7); for those, the source confirms the documented vulnerability. Paths are relative to `services/`.

Authentication: every operation tested here requires a valid token except `GET /workshop/api/shop/orders/{id}`. Identity requires authentication for all paths outside `/identity/api/auth/**` and a few listed paths (`identity/.../config/WebSecurityConfig.java` lines 78–92); workshop views use the `jwt_auth_required` decorator (`workshop/utils/jwt.py` line 32); community routes use `SetMiddlewareAuthentication` (`community/api/middlewares/middlewares.go` lines 56–64). An anonymous caller is therefore refused everywhere else.

| Rule | Category | Expected behaviour | Source | Challenge |
|---|---|---|---|---|
| vehicle-location-owner-only | BOLA | Vulnerable: the vehicle is looked up by its ID only, with no check of the caller; any logged-in user sees the owner's name, email and location | `identity/src/main/java/com/crapi/service/Impl/VehicleServiceImpl.java` lines 145–170 | 1 |
| service-report-owner-only | BOLA | Vulnerable: the report is looked up by its ID only, with no check of the caller | `workshop/crapi/mechanic/views.py` lines 208–244, lookup at line 235 | 2 |
| video-read-owner-only | BOLA | Enforced: the service loads the caller's own video and returns it only if its ID matches | `identity/.../service/Impl/ProfileServiceImpl.java` lines 122–133 | – |
| video-rename-owner-only | BOLA | Enforced, but the response is misleading: the video ID in the URL is ignored and the caller's **own** video is renamed (HTTP 200 if the caller has a video) | `ProfileServiceImpl.java` lines 142–157 | – |
| video-delete-owner-only | BOLA | Refused for everyone, including the owner ("This is an admin function"); the owner's case is over-restricted | `ProfileServiceImpl.java` lines 166–174; `identity/.../controller/ProfileController.java` lines 113–122 | – |
| order-read-owner-only | BOLA | Vulnerable: the view has no `jwt_auth_required` decorator and no check of the caller; anyone, including an anonymous caller, reads any order with the owner's email and payment details | `workshop/crapi/shop/views.py` lines 104–165, `get` at line 109 | – |
| order-update-owner-only | BOLA | Enforced: HTTP 403 unless the caller placed the order | `shop/views.py` lines 218–238, check at line 236 | – |
| order-return-owner-only | BOLA | Enforced: HTTP 403 unless the caller placed the order | `shop/views.py` lines 302–318, check at line 315 | – |
| admin-video-delete-admin-only | BFLA | Vulnerable: any logged-in user deletes any video; there is no role check | `ProfileServiceImpl.java` lines 183–195; `ProfileController.java` lines 129–137; the path is not under `/identity/management/admin/**`, the only path restricted to `ADMIN` (`WebSecurityConfig.java` lines 89–90) | 7 |
| workshop-users-admin-only | BFLA | Vulnerable: any logged-in user lists every user with their credit; there is no role check | `workshop/crapi/user/views.py` lines 35–60 | – |
| product-create-admin-only | BFLA | Vulnerable: any logged-in user adds a product; there is no role check | `shop/views.py` lines 82–101 | – |
| coupon-create-admin-only | BFLA | Vulnerable: any logged-in user adds a coupon; there is no role check | `community/api/router/routes.go` line 56; `community/api/controllers/coupon_controller.go` lines 31–57 | – |

## Expected violations per run

The checker tests every rule as `user1`, `user2`, `admin` and an anonymous caller. For owner rules, `user1` and `user2` each take a turn as owner. For `admin-video-delete-admin-only` the video belongs to `user1`.

| Rule | Expected violations | Which (caller → owner) |
|---|---|---|
| vehicle-location-owner-only | 4 | user2 → user1, admin → user1, user1 → user2, admin → user2 |
| service-report-owner-only | 4 | same pairs |
| order-read-owner-only | 6 | same pairs plus anonymous → user1 and anonymous → user2 |
| admin-video-delete-admin-only | 2 | user1, user2 |
| workshop-users-admin-only | 2 | user1, user2 |
| product-create-admin-only | 2 | user1, user2 |
| coupon-create-admin-only | 2 | user1, user2 |
| **Total** | **22** | 80 test cases in all (8 owner rules × 2 owners × 4 callers, 4 role rules × 4 callers) |

The 10 violations of challenges 1, 2 and 7 are documented by crAPI itself; the other 12 come from the source code alone.

## Negative controls and expected non-violations

- `video-read-owner-only`, `order-update-owner-only` and `order-return-owner-only` are enforced: 0 violations, and each owner's own call must be `allowed`.
- `video-rename-owner-only` is enforced but returns HTTP 200 to a caller who has a video of their own. A status-code-only check would report it.
- `video-delete-owner-only`: 0 violations, and the two owner cases are expected to be `over-restricted`, because crAPI refuses the documented operation for everyone.
- The administrator's calls on the four BFLA rules are expected to be `allowed`.

## Request-format correction made before the first run

`coupon_controller.go` decodes the request into `models.Coupon`, whose `Amount` field is a string (`community/api/models/coupon.go` line 33), whereas the OpenAPI description documents `amount` as an integer. The policy's coupon request was changed from `amount: 1` to `amount: "1"` (see DEVIATIONS.md). Who may create coupons, and the expected outcomes, are unchanged.
