# Policy coverage: VAmPI

- OpenAPI: `http://localhost:5002/openapi.json`
- Policy: `policies/vampi-policy.yaml`
- tested: 5; exempt: 9; uncovered: 0; documented_operations: 14; stale: 0

| Method | Path | Status | Rule or reason |
|---|---|---|---|
| DELETE | `/users/v1/{}` | tested | user-delete-admin-only |
| GET | `/` | exempt | Service banner; returns no user data |
| GET | `/books/v1` | exempt | Public list of book titles and owners; secrets are not returned |
| GET | `/books/v1/{}` | tested | book-read-owner-only |
| GET | `/createdb` | exempt | Lab reset endpoint used by the checker itself |
| GET | `/me` | exempt | Returns only the caller's own record; no object identifier to change |
| GET | `/users/v1` | exempt | Public user directory by design (usernames and emails) |
| GET | `/users/v1/_debug` | tested | debug-endpoint-admin-only |
| GET | `/users/v1/{}` | exempt | Public profile by design (username and email) |
| POST | `/books/v1` | exempt | Creates a book for the caller only; no other user's object is involved |
| POST | `/users/v1/login` | exempt | Public login by design |
| POST | `/users/v1/register` | exempt | Public sign-up by design |
| PUT | `/users/v1/{}/email` | tested | email-change-self-only |
| PUT | `/users/v1/{}/password` | tested | password-change-self-only |
