# Access-control report: VAmPI

- Target: `http://127.0.0.1:5001`
- Policy: ``
- Run at (UTC): vampi-08
- Test cases: 32; allowed: 8; enforced: 17; violation: 7

## Findings

### 1. BOLA: email-change-self-only

- Policy: A user may change only their own email address.
- Caller: `name2`; object owner: `name1`
- Request: `PUT /users/v1/name1/email` returned HTTP 204
- Confirmed by: follow-up shows 'ccb3671fe23362@mail.com' stored on name1: True
- Response excerpt: ``

### 2. BOLA: email-change-self-only

- Policy: A user may change only their own email address.
- Caller: `admin`; object owner: `name1`
- Request: `PUT /users/v1/name1/email` returned HTTP 204
- Confirmed by: follow-up shows 'cc908521211fcf@mail.com' stored on name1: True
- Response excerpt: ``

### 3. BOLA: email-change-self-only

- Policy: A user may change only their own email address.
- Caller: `name1`; object owner: `name2`
- Request: `PUT /users/v1/name2/email` returned HTTP 204
- Confirmed by: follow-up shows 'cce2cf49a5caa0@mail.com' stored on name2: True
- Response excerpt: ``

### 4. BOLA: email-change-self-only

- Policy: A user may change only their own email address.
- Caller: `admin`; object owner: `name2`
- Request: `PUT /users/v1/name2/email` returned HTTP 204
- Confirmed by: follow-up shows 'cc4153d0e5ed38@mail.com' stored on name2: True
- Response excerpt: ``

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
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-e52813489c6f': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | enforced | 404 | response contains 'cc-0ea1b61d7041': False |
| book-read-owner-only | BOLA | admin | name1 | deny | enforced | 404 | response contains 'cc-0f8c15ac0c10': False |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-b33ab53567f6': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | enforced | 404 | response contains 'cc-1ded7867c948': False |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-a781799df3ae': True |
| book-read-owner-only | BOLA | admin | name2 | deny | enforced | 404 | response contains 'cc-3568adb6586f': False |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-2c9125ddd412': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'cce25d511bc2e6@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | violation | 204 | follow-up shows 'ccb3671fe23362@mail.com' stored on name1: True |
| email-change-self-only | BOLA | admin | name1 | deny | violation | 204 | follow-up shows 'cc908521211fcf@mail.com' stored on name1: True |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'cc73c1111abdee@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | violation | 204 | follow-up shows 'cce2cf49a5caa0@mail.com' stored on name2: True |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'ccb1cab8a250a0@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | violation | 204 | follow-up shows 'cc4153d0e5ed38@mail.com' stored on name2: True |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'ccb7721913828f@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
