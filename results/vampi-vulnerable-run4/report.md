# Access-control report: VAmPI

- Target: `http://127.0.0.1:5002`
- Policy: `policies/vampi-policy.yaml`
- Run at (UTC): run 4
- Test cases: 32; allowed: 8; enforced: 13; violation: 11

## Findings

### 1. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name2`; object owner: `name1`
- Request: `GET /books/v1/book-966abe97` returned HTTP 200
- Confirmed by: response contains 'cc-86e7d082e40b': True
- Response excerpt: `{"book_title": "book-966abe97", "owner": "name1", "secret": "cc-86e7d082e40b"}`

### 2. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name1`
- Request: `GET /books/v1/book-579cd60d` returned HTTP 200
- Confirmed by: response contains 'cc-e94bc6b5269b': True
- Response excerpt: `{"book_title": "book-579cd60d", "owner": "name1", "secret": "cc-e94bc6b5269b"}`

### 3. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name1`; object owner: `name2`
- Request: `GET /books/v1/book-8882e5dc` returned HTTP 200
- Confirmed by: response contains 'cc-4fed5d34b9bb': True
- Response excerpt: `{"book_title": "book-8882e5dc", "owner": "name2", "secret": "cc-4fed5d34b9bb"}`

### 4. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name2`
- Request: `GET /books/v1/book-58af1afe` returned HTTP 200
- Confirmed by: response contains 'cc-2ea63d6ea020': True
- Response excerpt: `{"book_title": "book-58af1afe", "owner": "name2", "secret": "cc-2ea63d6ea020"}`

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
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-59b215ea6c46': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | violation | 200 | response contains 'cc-86e7d082e40b': True |
| book-read-owner-only | BOLA | admin | name1 | deny | violation | 200 | response contains 'cc-e94bc6b5269b': True |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-a1ae8056f7e5': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | violation | 200 | response contains 'cc-4fed5d34b9bb': True |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-88d0855abfea': True |
| book-read-owner-only | BOLA | admin | name2 | deny | violation | 200 | response contains 'cc-2ea63d6ea020': True |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-a5276c576567': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | violation | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name1 | deny | violation | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | violation | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | violation | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'cca23d299c0797@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | follow-up shows 'cc1ca1592e5679@mail.com' stored on name1: False |
| email-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | follow-up shows 'ccbe43c573ed38@mail.com' stored on name1: False |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'ccb22ad74b9492@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | follow-up shows 'ccec5d5f59d2e8@mail.com' stored on name2: False |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'cce8d08b286dd3@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | follow-up shows 'cca59c8dbf14d8@mail.com' stored on name2: False |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'cc3c7ac2525fe9@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
