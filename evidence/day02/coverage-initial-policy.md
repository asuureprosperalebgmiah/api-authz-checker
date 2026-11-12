# Policy coverage: VAmPI

- OpenAPI: `http://localhost:5002/openapi.json`
- Policy: `policies/vampi-policy.yaml`
- tested: 4; exempt: 0; uncovered: 10; documented_operations: 14; stale: 0

| Method | Path | Status | Rule or reason |
|---|---|---|---|
| DELETE | `/users/v1/{}` | tested | user-delete-admin-only |
| GET | `/` | uncovered |  |
| GET | `/books/v1` | uncovered |  |
| GET | `/books/v1/{}` | tested | book-read-owner-only |
| GET | `/createdb` | uncovered |  |
| GET | `/me` | uncovered |  |
| GET | `/users/v1` | uncovered |  |
| GET | `/users/v1/_debug` | tested | debug-endpoint-admin-only |
| GET | `/users/v1/{}` | uncovered |  |
| POST | `/books/v1` | uncovered |  |
| POST | `/users/v1/login` | uncovered |  |
| POST | `/users/v1/register` | uncovered |  |
| PUT | `/users/v1/{}/email` | uncovered |  |
| PUT | `/users/v1/{}/password` | tested | password-change-self-only |
