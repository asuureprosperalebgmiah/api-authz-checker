# Access-control report: VAmPI

- Target: `http://localhost:5001`
- Policy: `policies/vampi-policy.yaml`
- Run at (UTC): run 5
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
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-2fc5a24c30fc': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | enforced | 404 | response contains 'cc-91039c1347ab': False |
| book-read-owner-only | BOLA | admin | name1 | deny | enforced | 404 | response contains 'cc-40f05c4e1a76': False |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-a8d14d6d56d4': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | enforced | 404 | response contains 'cc-2a039c71f42b': False |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-d663a5d29be6': True |
| book-read-owner-only | BOLA | admin | name2 | deny | enforced | 404 | response contains 'cc-4ff04f5534c5': False |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-3823c097e29c': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'cc2f960b2d7f7b@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | follow-up shows 'cc685f1a7bf3e1@mail.com' stored on name1: False |
| email-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | follow-up shows 'cc57715e62207b@mail.com' stored on name1: False |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'cc5b40d8e47f33@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | follow-up shows 'ccd675269c9989@mail.com' stored on name2: False |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'cca4792941bd66@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | follow-up shows 'cce9598e4f124c@mail.com' stored on name2: False |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'cc136f0ea37713@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
