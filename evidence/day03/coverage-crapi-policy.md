# Policy coverage: OWASP crAPI API

- OpenAPI: `specs/crapi-1.1.5-openapi.json`
- Policy: `policies/crapi-policy.yaml`
- tested: 12; exempt: 32; uncovered: 0; documented_operations: 44; stale: 0

| Method | Path | Status | Rule or reason |
|---|---|---|---|
| DELETE | `/identity/api/v2/admin/videos/{}` | tested | admin-video-delete-admin-only |
| DELETE | `/identity/api/v2/user/videos/{}` | tested | video-delete-owner-only |
| GET | `/community/api/v2/community/posts/recent` | exempt | Community feed is readable by every user by design |
| GET | `/community/api/v2/community/posts/{}` | exempt | Community posts are readable by every user by design |
| GET | `/identity/api/v2/user/dashboard` | exempt | Returns the caller's own record only; no object identifier in the request |
| GET | `/identity/api/v2/user/videos/convert_video` | exempt | Video conversion; command injection is out of scope |
| GET | `/identity/api/v2/user/videos/{}` | tested | video-read-owner-only |
| GET | `/identity/api/v2/vehicle/vehicles` | exempt | Returns the caller's own vehicles only; used by the checker to find a vehicle ID |
| GET | `/identity/api/v2/vehicle/{}/location` | tested | vehicle-location-owner-only |
| GET | `/workshop/api/management/users/all` | tested | workshop-users-admin-only |
| GET | `/workshop/api/mechanic` | exempt | Every user chooses from the mechanic list by design |
| GET | `/workshop/api/mechanic/mechanic_report` | tested | service-report-owner-only |
| GET | `/workshop/api/mechanic/receive_report` | exempt | Internal callback that contact_mechanic calls to file a report; request forgery is out of scope |
| GET | `/workshop/api/mechanic/service_requests` | exempt | Lists requests for the caller's own mechanic record; an unauthorised caller has no record, so a missing role check cannot be observed in the response |
| GET | `/workshop/api/shop/orders/all` | exempt | Returns the caller's own orders only; no object identifier in the request |
| GET | `/workshop/api/shop/orders/{}` | tested | order-read-owner-only |
| GET | `/workshop/api/shop/products` | exempt | Shop catalogue is readable by every user by design |
| GET | `/workshop/api/shop/return_qr_code` | exempt | Static QR image shown for every return; contains no user data |
| POST | `/community/api/v2/community/posts` | exempt | Every user may post in the community by design |
| POST | `/community/api/v2/community/posts/{}/comment` | exempt | Every user may comment on any post by design |
| POST | `/community/api/v2/coupon/new-coupon` | tested | coupon-create-admin-only |
| POST | `/community/api/v2/coupon/validate-coupon` | exempt | Every user may check a coupon code by design; used by the checker as a follow-up |
| POST | `/identity/api/auth/forget-password` | exempt | Public password recovery by design; authentication flaws are out of scope |
| POST | `/identity/api/auth/login` | exempt | Public login by design |
| POST | `/identity/api/auth/signup` | exempt | Public sign-up by design |
| POST | `/identity/api/auth/v2.7/user/login-with-token` | exempt | Login method; authentication flaws are out of scope |
| POST | `/identity/api/auth/v2/check-otp` | exempt | Password-recovery step; authentication flaws are out of scope |
| POST | `/identity/api/auth/v3/check-otp` | exempt | Password-recovery step; authentication flaws are out of scope |
| POST | `/identity/api/auth/v4.0/user/login-with-token` | exempt | Login method; authentication flaws are out of scope |
| POST | `/identity/api/v2/user/change-email` | exempt | Acts on the caller's own account only; no object identifier in the request |
| POST | `/identity/api/v2/user/pictures` | exempt | Updates the caller's own picture only; no object identifier in the request |
| POST | `/identity/api/v2/user/reset-password` | exempt | Acts on the caller's own account only; no object identifier in the request |
| POST | `/identity/api/v2/user/verify-email-token` | exempt | Acts on the caller's own account only; no object identifier in the request |
| POST | `/identity/api/v2/user/videos` | exempt | Creates a video for the caller only; used by the checker to create test objects |
| POST | `/identity/api/v2/vehicle/add_vehicle` | exempt | Adds a vehicle to the caller's own account; used by the checker |
| POST | `/identity/api/v2/vehicle/resend_email` | exempt | Re-sends the caller's own vehicle email; no object identifier in the request |
| POST | `/workshop/api/mechanic/signup` | exempt | Public mechanic registration by design |
| POST | `/workshop/api/merchant/contact_mechanic` | exempt | Creates a service request for the caller's own vehicle; used by the checker. Request forgery and rate limiting are out of scope |
| POST | `/workshop/api/shop/apply_coupon` | exempt | Applies a coupon to the caller's own balance; no object identifier in the request |
| POST | `/workshop/api/shop/orders` | exempt | Creates an order for the caller only; used by the checker to create test objects |
| POST | `/workshop/api/shop/orders/return_order` | tested | order-return-owner-only |
| POST | `/workshop/api/shop/products` | tested | product-create-admin-only |
| PUT | `/identity/api/v2/user/videos/{}` | tested | video-rename-owner-only |
| PUT | `/workshop/api/shop/orders/{}` | tested | order-update-owner-only |
