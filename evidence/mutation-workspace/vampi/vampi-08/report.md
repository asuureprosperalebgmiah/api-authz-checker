# Access-control report: VAmPI

- Target: `http://127.0.0.1:5101`
- Policy: ``
- Run at (UTC): vampi-08
- Test cases: 32; allowed: 8; enforced: 17; violation: 7

## Findings

### 1. BOLA: email-change-self-only

- Policy: A user may change only their own email address.
- Caller: `name2`; object owner: `name1`
- Request: `PUT /users/v1/name1/email` returned HTTP 204
- Confirmed by: follow-up shows 'ccb69cb0356a66@mail.com' stored on name1: True
- Response excerpt: ``

### 2. BOLA: email-change-self-only

- Policy: A user may change only their own email address.
- Caller: `admin`; object owner: `name1`
- Request: `PUT /users/v1/name1/email` returned HTTP 204
- Confirmed by: follow-up shows 'cca691b39d5789@mail.com' stored on name1: True
- Response excerpt: ``

### 3. BOLA: email-change-self-only

- Policy: A user may change only their own email address.
- Caller: `name1`; object owner: `name2`
- Request: `PUT /users/v1/name2/email` returned HTTP 204
- Confirmed by: follow-up shows 'cc8accbbf697d5@mail.com' stored on name2: True
- Response excerpt: ``

### 4. BOLA: email-change-self-only

- Policy: A user may change only their own email address.
- Caller: `admin`; object owner: `name2`
- Request: `PUT /users/v1/name2/email` returned HTTP 204
- Confirmed by: follow-up shows 'cc771b48628c8c@mail.com' stored on name2: True
- Response excerpt: ``

### 5. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `name1`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{"users":[{"admin":false,"email":"mail1@mail.com","password":"pass1","username":"name1"},{"admin":false,"email":"mail2@mail.com","password":"pass2","username":"`

### 6. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `name2`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{"users":[{"admin":false,"email":"mail1@mail.com","password":"pass1","username":"name1"},{"admin":false,"email":"mail2@mail.com","password":"pass2","username":"`

### 7. BFLA: debug-endpoint-admin-only

- Policy: Only administrators may list all users with their passwords.
- Caller: `anonymous`
- Request: `GET /users/v1/_debug` returned HTTP 200
- Confirmed by: response contains '"password"': True
- Response excerpt: `{"users":[{"admin":false,"email":"mail1@mail.com","password":"pass1","username":"name1"},{"admin":false,"email":"mail2@mail.com","password":"pass2","username":"`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-cbe6cf1c09f4': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | enforced | 404 | response contains 'cc-dbc6160812a3': False |
| book-read-owner-only | BOLA | admin | name1 | deny | enforced | 404 | response contains 'cc-91ad3f801cd1': False |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-285fa80d0c89': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | enforced | 404 | response contains 'cc-c25e8b07fc30': False |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-46771c350e1e': True |
| book-read-owner-only | BOLA | admin | name2 | deny | enforced | 404 | response contains 'cc-5cc7672e903f': False |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-c87b7b807358': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | owner name2 can still log in with original password: True |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'cc43cae24d457e@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | violation | 204 | follow-up shows 'ccb69cb0356a66@mail.com' stored on name1: True |
| email-change-self-only | BOLA | admin | name1 | deny | violation | 204 | follow-up shows 'cca691b39d5789@mail.com' stored on name1: True |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'ccbf86aa4ee839@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | violation | 204 | follow-up shows 'cc8accbbf697d5@mail.com' stored on name2: True |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'ccb7499ba3c409@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | violation | 204 | follow-up shows 'cc771b48628c8c@mail.com' stored on name2: True |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'cc68f9ddd85aeb@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
