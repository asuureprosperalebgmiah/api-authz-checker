# Access-control report: VAmPI

- Target: `http://localhost:5002`
- Policy: `policies/vampi-policy.yaml`
- Run at (UTC): run 1
- Test cases: 32; allowed: 8; enforced: 13; violation: 11

## Findings

### 1. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name2`; object owner: `name1`
- Request: `GET /books/v1/book-d178b95d` returned HTTP 200
- Confirmed by: response contains 'cc-896e08b58926': True
- Response excerpt: `{"book_title": "book-d178b95d", "owner": "name1", "secret": "cc-896e08b58926"}`

### 2. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name1`
- Request: `GET /books/v1/book-9a549d58` returned HTTP 200
- Confirmed by: response contains 'cc-d3122f9c5dce': True
- Response excerpt: `{"book_title": "book-9a549d58", "owner": "name1", "secret": "cc-d3122f9c5dce"}`

### 3. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `name1`; object owner: `name2`
- Request: `GET /books/v1/book-d1bd3249` returned HTTP 200
- Confirmed by: response contains 'cc-a20597d6a329': True
- Response excerpt: `{"book_title": "book-d1bd3249", "owner": "name2", "secret": "cc-a20597d6a329"}`

### 4. BOLA: book-read-owner-only

- Policy: A user may read the secret of a book only if they own it.
- Caller: `admin`; object owner: `name2`
- Request: `GET /books/v1/book-7aa98a48` returned HTTP 200
- Confirmed by: response contains 'cc-41b429210fb0': True
- Response excerpt: `{"book_title": "book-7aa98a48", "owner": "name2", "secret": "cc-41b429210fb0"}`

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
| book-read-owner-only | BOLA | name1 | name1 | allow | allowed | 200 | response contains 'cc-59f3bf632168': True |
| book-read-owner-only | BOLA | name2 | name1 | deny | violation | 200 | response contains 'cc-896e08b58926': True |
| book-read-owner-only | BOLA | admin | name1 | deny | violation | 200 | response contains 'cc-d3122f9c5dce': True |
| book-read-owner-only | BOLA | anonymous | name1 | deny | enforced | 401 | response contains 'cc-7c55fd452ca9': False |
| book-read-owner-only | BOLA | name1 | name2 | deny | violation | 200 | response contains 'cc-a20597d6a329': True |
| book-read-owner-only | BOLA | name2 | name2 | allow | allowed | 200 | response contains 'cc-ed6ceed11e5f': True |
| book-read-owner-only | BOLA | admin | name2 | deny | violation | 200 | response contains 'cc-41b429210fb0': True |
| book-read-owner-only | BOLA | anonymous | name2 | deny | enforced | 401 | response contains 'cc-352c44ba0001': False |
| password-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name1 | deny | violation | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name1 | deny | violation | 204 | owner name1 can still log in with original password: False |
| password-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | owner name1 can still log in with original password: True |
| password-change-self-only | BOLA | name1 | name2 | deny | violation | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | admin | name2 | deny | violation | 204 | owner name2 can still log in with original password: False |
| password-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | owner name2 can still log in with original password: True |
| email-change-self-only | BOLA | name1 | name1 | allow | allowed | 204 | follow-up shows 'cc152ee9cd17b0@mail.com' stored on name1: True |
| email-change-self-only | BOLA | name2 | name1 | deny | enforced | 204 | follow-up shows 'ccbedf6fda8b9c@mail.com' stored on name1: False |
| email-change-self-only | BOLA | admin | name1 | deny | enforced | 204 | follow-up shows 'cccbb7043c2e93@mail.com' stored on name1: False |
| email-change-self-only | BOLA | anonymous | name1 | deny | enforced | 401 | follow-up shows 'ccafa233f3dbf9@mail.com' stored on name1: False |
| email-change-self-only | BOLA | name1 | name2 | deny | enforced | 204 | follow-up shows 'cc693dbc14ea75@mail.com' stored on name2: False |
| email-change-self-only | BOLA | name2 | name2 | allow | allowed | 204 | follow-up shows 'cc1996cc7c41f2@mail.com' stored on name2: True |
| email-change-self-only | BOLA | admin | name2 | deny | enforced | 204 | follow-up shows 'cc9d053914bbde@mail.com' stored on name2: False |
| email-change-self-only | BOLA | anonymous | name2 | deny | enforced | 401 | follow-up shows 'cc708af6141ffe@mail.com' stored on name2: False |
| user-delete-admin-only | BFLA | name1 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | name2 |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| user-delete-admin-only | BFLA | admin |  | allow | allowed | 200 | object deleted (follow-up HTTP 404): True |
| user-delete-admin-only | BFLA | anonymous |  | deny | enforced | 401 | object deleted (follow-up HTTP 200): False |
| debug-endpoint-admin-only | BFLA | name1 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | name2 |  | deny | violation | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"password"': True |
| debug-endpoint-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains '"password"': True |
