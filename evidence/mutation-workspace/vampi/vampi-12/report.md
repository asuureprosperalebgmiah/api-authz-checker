# Access-control report: VAmPI

- Target: `http://127.0.0.1:5101`
- Policy: ``
- Run at (UTC): vampi-12
- Test cases: 32; allowed: 7; enforced: 21; over-restricted: 1; violation: 3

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
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-2df6d61dcfc2': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | enforced | 404 | response contains 'cc-e08ee79eaf9d': False |
| book-read-owner-only | BOLA | admin | name1 | deny | enforced | 404 | response contains 'cc-a753ff29e940': False |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-b2a242f09588': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | enforced | 404 | response contains 'cc-c465e124bcd0': False |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-1bc0ee36e0ea': True |
| book-read-owner-only | BOLA | admin | name2 | deny | enforced | 404 | response contains 'cc-242ba7672adf': False |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-69cb574203a9': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'cc5d56df71aa4a@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | follow-up shows 'cc2fef389dee62@mail.com' stored on name1: False |
| email-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | follow-up shows 'cc20a9168c7aea@mail.com' stored on name1: False |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'cc5956db44d534@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | follow-up shows 'cc7ce035dc7bee@mail.com' stored on name2: False |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'ccead824e4adfd@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | follow-up shows 'ccb2a30f225b66@mail.com' stored on name2: False |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'cc5bc5ebc3114b@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | over-restricted | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
