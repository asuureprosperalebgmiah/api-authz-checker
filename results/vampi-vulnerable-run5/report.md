# Access-control report: VAmPI

- Target: `http://127.0.0.1:5002`
- Policy: `policies/vampi-policy.yaml`
- Run at (UTC): run 5
- Test cases: 32; allowed: 8; enforced: 13; violation: 11

## Findings

### 1. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name2`; object owner: `name1`
- Request: `GET /books/v1/book-d3e4927b` returned HTTP 200
- Confirmed by: response contains 'cc-e12bbb3d6fcf': True
- Response excerpt: `{"book_title": "book-d3e4927b", "owner": "name1", "secret": "cc-e12bbb3d6fcf"}`

### 2. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name1`
- Request: `GET /books/v1/book-a2ac8987` returned HTTP 200
- Confirmed by: response contains 'cc-5732695e6bb5': True
- Response excerpt: `{"book_title": "book-a2ac8987", "owner": "name1", "secret": "cc-5732695e6bb5"}`

### 3. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name1`; object owner: `name2`
- Request: `GET /books/v1/book-56b2d10b` returned HTTP 200
- Confirmed by: response contains 'cc-48c24a1a1ca4': True
- Response excerpt: `{"book_title": "book-56b2d10b", "owner": "name2", "secret": "cc-48c24a1a1ca4"}`

### 4. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name2`
- Request: `GET /books/v1/book-33dc773c` returned HTTP 200
- Confirmed by: response contains 'cc-69b9f5e65316': True
- Response excerpt: `{"book_title": "book-33dc773c", "owner": "name2", "secret": "cc-69b9f5e65316"}`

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
- Response excerpt: `{
  "users": [
    {
      "admin": false,
      "email": "mail1@mail.com",
      "password": "pass1",
      "username": "name1"
    },
    {
      "admin": fal`

### 10. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `name2`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{
  "users": [
    {
      "admin": false,
      "email": "mail1@mail.com",
      "password": "pass1",
      "username": "name1"
    },
    {
      "admin": fal`

### 11. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `anonymous`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{
  "users": [
    {
      "admin": false,
      "email": "mail1@mail.com",
      "password": "pass1",
      "username": "name1"
    },
    {
      "admin": fal`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-0718b5d08f91': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | violation | 200 | response contains 'cc-e12bbb3d6fcf': True |
| book-read-owner-only | BOLA | admin | name1 | deny | violation | 200 | response contains 'cc-5732695e6bb5': True |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-f083903a437a': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | violation | 200 | response contains 'cc-48c24a1a1ca4': True |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-6951545bf043': True |
| book-read-owner-only | BOLA | admin | name2 | deny | violation | 200 | response contains 'cc-69b9f5e65316': True |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-9eec7444b257': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | violation | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name1 | deny | violation | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | violation | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | violation | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'cc4e3fc20c655c@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | follow-up shows 'cc1c302c407b74@mail.com' stored on name1: False |
| email-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | follow-up shows 'cc9cd8f9d03e18@mail.com' stored on name1: False |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'ccdc3679125630@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | follow-up shows 'cc0fc8e84a1a32@mail.com' stored on name2: False |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'ccdd16cc2b1fec@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | follow-up shows 'cc236a6e795383@mail.com' stored on name2: False |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'cc8d7181cb87b5@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
