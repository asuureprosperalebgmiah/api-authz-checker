# Access-control report: VAmPI

- Target: `http://127.0.0.1:5001`
- Policy: ``
- Run at (UTC): vampi-03
- Test cases: 32; allowed: 8; enforced: 21; violation: 3

## Findings

### 1. BFLA: debug-endpoint-admin-only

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

### 2. BFLA: debug-endpoint-admin-only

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

### 3. BFLA: debug-endpoint-admin-only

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
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-f4e18a8e2207': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | enforced | 404 | response contains 'cc-b313430b806f': False |
| book-read-owner-only | BOLA | admin | name1 | deny | enforced | 404 | response contains 'cc-9f9e60195f82': False |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-8d536082de52': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | enforced | 404 | response contains 'cc-114f80c1b32a': False |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-228c2808b492': True |
| book-read-owner-only | BOLA | admin | name2 | deny | enforced | 404 | response contains 'cc-3165acf3a2fd': False |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-0e5ba88320a2': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'ccf2d9be90eed6@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | follow-up shows 'cc86b1792b4c3d@mail.com' stored on name1: False |
| email-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | follow-up shows 'cc6ca9d4eee82b@mail.com' stored on name1: False |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'cc34bde4033057@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | follow-up shows 'ccd847e32f2117@mail.com' stored on name2: False |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'ccd90c91bba8e4@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | follow-up shows 'cc9f35a048db8f@mail.com' stored on name2: False |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'ccab8a862a22ca@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
