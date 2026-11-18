# Access-control report: VAmPI

- Target: `http://127.0.0.1:5001`
- Policy: ``
- Run at (UTC): vampi-05
- Test cases: 32; allowed: 8; enforced: 17; violation: 7

## Findings

### 1. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name2`; object owner: `name1`
- Request: `GET /books/v1/book-826e5556` returned HTTP 200
- Confirmed by: response contains 'cc-ccbee3081594': True
- Response excerpt: `{"book_title": "book-826e5556", "owner": "name1", "secret": "cc-ccbee3081594"}`

### 2. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name1`
- Request: `GET /books/v1/book-1549b6cd` returned HTTP 200
- Confirmed by: response contains 'cc-1ed68b21053a': True
- Response excerpt: `{"book_title": "book-1549b6cd", "owner": "name1", "secret": "cc-1ed68b21053a"}`

### 3. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name1`; object owner: `name2`
- Request: `GET /books/v1/book-f88e9900` returned HTTP 200
- Confirmed by: response contains 'cc-4b826444940e': True
- Response excerpt: `{"book_title": "book-f88e9900", "owner": "name2", "secret": "cc-4b826444940e"}`

### 4. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name2`
- Request: `GET /books/v1/book-8db6344b` returned HTTP 200
- Confirmed by: response contains 'cc-167e18a3ac32': True
- Response excerpt: `{"book_title": "book-8db6344b", "owner": "name2", "secret": "cc-167e18a3ac32"}`

### 5. BFLA: debug-endpoint-admin-only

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

### 6. BFLA: debug-endpoint-admin-only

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

### 7. BFLA: debug-endpoint-admin-only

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
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-0f5dcaf4f89d': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | violation | 200 | response contains 'cc-ccbee3081594': True |
| book-read-owner-only | BOLA | admin | name1 | deny | violation | 200 | response contains 'cc-1ed68b21053a': True |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-026e97e41d95': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | violation | 200 | response contains 'cc-4b826444940e': True |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-d50d920269ce': True |
| book-read-owner-only | BOLA | admin | name2 | deny | violation | 200 | response contains 'cc-167e18a3ac32': True |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-f00246721a77': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'ccf749ff3c6610@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | follow-up shows 'ccc5c3f0f17dc8@mail.com' stored on name1: False |
| email-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | follow-up shows 'cc5c4446253a07@mail.com' stored on name1: False |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'cc4791871a3a9b@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | follow-up shows 'cc9d688c2a8cfb@mail.com' stored on name2: False |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'cccbe8cb2c0cc6@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | follow-up shows 'cc99d4eb2bfef5@mail.com' stored on name2: False |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'cc85d58e259b33@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
