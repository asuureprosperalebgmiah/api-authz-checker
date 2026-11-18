# Access-control report: VAmPI

- Target: `http://127.0.0.1:5101`
- Policy: ``
- Run at (UTC): reference 3
- Test cases: 32; allowed: 8; enforced: 21; violation: 3

## Findings

### 1. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `name1`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{"users":[{"admin":false,"email":"mail1@mail.com","password":"pass1","username":"name1"},{"admin":false,"email":"mail2@mail.com","password":"pass2","username":"`

### 2. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `name2`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{"users":[{"admin":false,"email":"mail1@mail.com","password":"pass1","username":"name1"},{"admin":false,"email":"mail2@mail.com","password":"pass2","username":"`

### 3. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `anonymous`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{"users":[{"admin":false,"email":"mail1@mail.com","password":"pass1","username":"name1"},{"admin":false,"email":"mail2@mail.com","password":"pass2","username":"`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-2b92c3068cce': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | enforced | 404 | response contains 'cc-7ccfd41f9cf0': False |
| book-read-owner-only | BOLA | admin | name1 | deny | enforced | 404 | response contains 'cc-a3e8d762f096': False |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-617e70ed7e27': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | enforced | 404 | response contains 'cc-4543e5b17be4': False |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-c59f8496184c': True |
| book-read-owner-only | BOLA | admin | name2 | deny | enforced | 404 | response contains 'cc-c97394413b05': False |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-9d75d69831a5': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'cc4df2d0365e64@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | follow-up shows 'cc0aacb2886293@mail.com' stored on name1: False |
| email-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | follow-up shows 'cc07929f3ce497@mail.com' stored on name1: False |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'cc73b464369a75@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | follow-up shows 'cc8c2430587690@mail.com' stored on name2: False |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'cc33bbff701fa4@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | follow-up shows 'cce5f35bb15696@mail.com' stored on name2: False |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'cc6bd630b3a49b@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
