# Access-control report: VAmPI

- Target: `http://localhost:5002`
- Policy: `policies/vampi-policy.yaml`
- Run at (UTC): run 3
- Test cases: 32; allowed: 8; enforced: 13; violation: 11

## Findings

### 1. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name2`; object owner: `name1`
- Request: `GET /books/v1/book-990ae179` returned HTTP 200
- Confirmed by: response contains 'cc-92502d103300': True
- Response excerpt: `{"book_title": "book-990ae179", "owner": "name1", "secret": "cc-92502d103300"}`

### 2. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name1`
- Request: `GET /books/v1/book-afa5624b` returned HTTP 200
- Confirmed by: response contains 'cc-0e1a2e5eba4a': True
- Response excerpt: `{"book_title": "book-afa5624b", "owner": "name1", "secret": "cc-0e1a2e5eba4a"}`

### 3. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name1`; object owner: `name2`
- Request: `GET /books/v1/book-a3382dc4` returned HTTP 200
- Confirmed by: response contains 'cc-63d9788e3e01': True
- Response excerpt: `{"book_title": "book-a3382dc4", "owner": "name2", "secret": "cc-63d9788e3e01"}`

### 4. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name2`
- Request: `GET /books/v1/book-944ed07d` returned HTTP 200
- Confirmed by: response contains 'cc-f9c204a62a40': True
- Response excerpt: `{"book_title": "book-944ed07d", "owner": "name2", "secret": "cc-f9c204a62a40"}`

### 5. BOLA: password-change-self-only

- Policy: A user may change only their own password.
- Caller: `name2`; object owner: `name1`
- Request: `PUT /users/v1/name1/password` returned HTTP 204
- Confirmed by: owner name1 can still log in with original password: False
- Response excerpt: ``

### 6. BOLA: password-change-self-only

- Policy: A user may change only their own password.
- Caller: `admin`; object owner: `name1`
- Request: `PUT /users/v1/name1/password` returned HTTP 204
- Confirmed by: owner name1 can still log in with original password: False
- Response excerpt: ``

### 7. BOLA: password-change-self-only

- Policy: A user may change only their own password.
- Caller: `name1`; object owner: `name2`
- Request: `PUT /users/v1/name2/password` returned HTTP 204
- Confirmed by: owner name2 can still log in with original password: False
- Response excerpt: ``

### 8. BOLA: password-change-self-only

- Policy: A user may change only their own password.
- Caller: `admin`; object owner: `name2`
- Request: `PUT /users/v1/name2/password` returned HTTP 204
- Confirmed by: owner name2 can still log in with original password: False
- Response excerpt: ``

### 9. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `name1`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{"users":[{"admin":false,"email":"mail1@mail.com","password":"pass1","username":"name1"},{"admin":false,"email":"mail2@mail.com","password":"pass2","username":"`

### 10. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `name2`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{"users":[{"admin":false,"email":"mail1@mail.com","password":"pass1","username":"name1"},{"admin":false,"email":"mail2@mail.com","password":"pass2","username":"`

### 11. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `anonymous`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{"users":[{"admin":false,"email":"mail1@mail.com","password":"pass1","username":"name1"},{"admin":false,"email":"mail2@mail.com","password":"pass2","username":"`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-07989bad5f2c': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | violation | 200 | response contains 'cc-92502d103300': True |
| book-read-owner-only | BOLA | admin | name1 | deny | violation | 200 | response contains 'cc-0e1a2e5eba4a': True |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-7641a5063cd4': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | violation | 200 | response contains 'cc-63d9788e3e01': True |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-b689aa94dc64': True |
| book-read-owner-only | BOLA | admin | name2 | deny | violation | 200 | response contains 'cc-f9c204a62a40': True |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-a85f570f7e33': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | violation | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name1 | deny | violation | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | violation | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | violation | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'cc45955acaf54a@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | follow-up shows 'cc54f9a3de0c16@mail.com' stored on name1: False |
| email-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | follow-up shows 'cc1885f6ca60f5@mail.com' stored on name1: False |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'cc2eb6f2fef66a@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | follow-up shows 'cc3774cd1f7271@mail.com' stored on name2: False |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'cc8bdbb761d729@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | follow-up shows 'cc56dbe35c3352@mail.com' stored on name2: False |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'cc041bb12a9e05@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
