# Access-control report: crAPI

- Target: `http://127.0.0.1:8888`
- Policy: ``
- Run at (UTC): crapi-08 retry
- Test cases: 80; allowed: 12; enforced: 26; inconclusive: 24; over-restricted: 2; violation: 16

## Findings

### 1. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user2`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/02358e16-5368-4978-aa0b-7215d6b6e4f8/location` returned HTTP 200
- Confirmed by: response contains 'cce98479a6@example.com': True
- Response excerpt: `{"carId":"02358e16-5368-4978-aa0b-7215d6b6e4f8","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"cce98479a6","email":"cce9`

### 2. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/02358e16-5368-4978-aa0b-7215d6b6e4f8/location` returned HTTP 200
- Confirmed by: response contains 'cce98479a6@example.com': True
- Response excerpt: `{"carId":"02358e16-5368-4978-aa0b-7215d6b6e4f8","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"cce98479a6","email":"cce9`

### 3. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user1`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/59e82193-efda-45af-9203-74bcf9a086a4/location` returned HTTP 200
- Confirmed by: response contains 'cc26d5c359@example.com': True
- Response excerpt: `{"carId":"59e82193-efda-45af-9203-74bcf9a086a4","vehicleLocation":{"id":3,"latitude":"37.746880","longitude":"-84.301460"},"fullName":"cc26d5c359","email":"cc26`

### 4. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/59e82193-efda-45af-9203-74bcf9a086a4/location` returned HTTP 200
- Confirmed by: response contains 'cc26d5c359@example.com': True
- Response excerpt: `{"carId":"59e82193-efda-45af-9203-74bcf9a086a4","vehicleLocation":{"id":3,"latitude":"37.746880","longitude":"-84.301460"},"fullName":"cc26d5c359","email":"cc26`

### 5. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=145` returned HTTP 200
- Confirmed by: response contains 'cc-c919dcce54e6': True
- Response excerpt: `{"id":145,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":418,"vin":"12TR23F573PL39EFV","owner":{`

### 6. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=146` returned HTTP 200
- Confirmed by: response contains 'cc-ccdf5f7636be': True
- Response excerpt: `{"id":146,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":418,"vin":"12TR23F573PL39EFV","owner":{`

### 7. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=148` returned HTTP 200
- Confirmed by: response contains 'cc-0c8c97a51079': True
- Response excerpt: `{"id":148,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":419,"vin":"905K2112NB4CN425Z","owner":{`

### 8. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=150` returned HTTP 200
- Confirmed by: response contains 'cc-efe8ce85d746': True
- Response excerpt: `{"id":150,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":419,"vin":"905K2112NB4CN425Z","owner":{`

### 9. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user1`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/218` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-1f998bc4caed': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 10. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user2`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/219` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-1e420609ea36': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 11. BFLA: workshop-users-admin-only

- Policy: Only administrators may list every user of the workshop with their credit.
- Caller: `user1`
- Request: `GET /workshop/api/management/users/all` returned HTTP 200
- Confirmed by: response contains 'available_credit': True
- Response excerpt: `{"users":[{"user":{"email":"adam007@example.com","number":"9876895423"},"available_credit":100.0},{"user":{"email":"pogba006@example.com","number":"9876570006"}`

### 12. BFLA: workshop-users-admin-only

- Policy: Only administrators may list every user of the workshop with their credit.
- Caller: `user2`
- Request: `GET /workshop/api/management/users/all` returned HTTP 200
- Confirmed by: response contains 'available_credit': True
- Response excerpt: `{"users":[{"user":{"email":"adam007@example.com","number":"9876895423"},"available_credit":100.0},{"user":{"email":"pogba006@example.com","number":"9876570006"}`

### 13. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user1`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-5c8d31981f44"': True
- Response excerpt: `{"id":51,"name":"cc-5c8d31981f44","price":"1.00","image_url":"images/seat.svg"}`

### 14. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user2`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-7de33607d66e"': True
- Response excerpt: `{"id":52,"name":"cc-7de33607d66e","price":"1.00","image_url":"images/seat.svg"}`

### 15. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user1`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'ccbf3629c628d4' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

### 16. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user2`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc1621d6a1b243' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| vehicle-location-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cce98479a6@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cce98479a6@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cce98479a6@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cce98479a6@example.com': False |
| vehicle-location-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc26d5c359@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc26d5c359@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc26d5c359@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc26d5c359@example.com': False |
| service-report-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-5530734f565b': True |
| service-report-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc-c919dcce54e6': True |
| service-report-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc-ccdf5f7636be': True |
| service-report-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-96aa27721920': False |
| service-report-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc-0c8c97a51079': True |
| service-report-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-06b97681dda4': True |
| service-report-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc-efe8ce85d746': True |
| service-report-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-128338b4be7b': False |
| video-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-e24ba2bc7713': True |
| video-read-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | response contains 'cc-5667494b8b4d': False |
| video-read-owner-only | BOLA | admin | user1 | deny | enforced | 404 | response contains 'cc-513c6242fafc': False |
| video-read-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-30862fee0740': False |
| video-read-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | response contains 'cc-d3c432ca909a': False |
| video-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-7f841fd61160': True |
| video-read-owner-only | BOLA | admin | user2 | deny | enforced | 404 | response contains 'cc-18079ba4d248': False |
| video-read-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-c50e7145c90e': False |
| video-rename-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows 'cc-f46cdf55a3e6' stored on 214: True |
| video-rename-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up shows 'cc-297617d7ac53' stored on 214: False |
| video-rename-owner-only | BOLA | admin | user1 | deny | enforced | 200 | follow-up shows 'cc-ba62834409be' stored on 214: False |
| video-rename-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows 'cc-8c186162e273' stored on 214: False |
| video-rename-owner-only | BOLA | user1 | user2 | deny | enforced | 200 | follow-up shows 'cc-76c4307fdafd' stored on 215: False |
| video-rename-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows 'cc-8cc0552b5d26' stored on 215: True |
| video-rename-owner-only | BOLA | admin | user2 | deny | enforced | 200 | follow-up shows 'cc-3b5414bae730' stored on 215: False |
| video-rename-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows 'cc-b9f8d0096a76' stored on 215: False |
| video-delete-owner-only | BOLA | user1 | user1 | allow | over-restricted | 404 | follow-up no longer shows 'cc-2a0f29837686': False |
| video-delete-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-c2f5c634e7d9': False |
| video-delete-owner-only | BOLA | admin | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-4bbc33e29e8c': False |
| video-delete-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-7f7cb908c043': False |
| video-delete-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-1dbc2f6992ba': False |
| video-delete-owner-only | BOLA | user2 | user2 | allow | over-restricted | 404 | follow-up no longer shows 'cc-78c028b439b0': False |
| video-delete-owner-only | BOLA | admin | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-957520fd89e3': False |
| video-delete-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up no longer shows 'cc-c6984a373044': False |
| order-read-owner-only | BOLA | user1 | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-read-owner-only | BOLA | user2 | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-read-owner-only | BOLA | admin | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-read-owner-only | BOLA | anonymous | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-read-owner-only | BOLA | user1 | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-read-owner-only | BOLA | user2 | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-read-owner-only | BOLA | admin | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-read-owner-only | BOLA | anonymous | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-update-owner-only | BOLA | user1 | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-update-owner-only | BOLA | user2 | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-update-owner-only | BOLA | admin | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-update-owner-only | BOLA | anonymous | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-update-owner-only | BOLA | user1 | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-update-owner-only | BOLA | user2 | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-update-owner-only | BOLA | admin | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-update-owner-only | BOLA | anonymous | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-return-owner-only | BOLA | user1 | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-return-owner-only | BOLA | user2 | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-return-owner-only | BOLA | admin | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-return-owner-only | BOLA | anonymous | user1 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-return-owner-only | BOLA | user1 | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-return-owner-only | BOLA | user2 | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-return-owner-only | BOLA | admin | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| order-return-owner-only | BOLA | anonymous | user2 |  | inconclusive |  | setup failed: POST /workshop/api/shop/orders returned HTTP 500 |
| admin-video-delete-admin-only | BFLA | user1 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-1f998bc4caed': True |
| admin-video-delete-admin-only | BFLA | user2 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-1e420609ea36': True |
| admin-video-delete-admin-only | BFLA | admin | user1 | allow | allowed | 200 | follow-up no longer shows 'cc-7a97d344b43a': True |
| admin-video-delete-admin-only | BFLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-2c8693f07176': False |
| workshop-users-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains 'available_credit': False |
| product-create-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains '"name":"cc-5c8d31981f44"': True |
| product-create-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains '"name":"cc-7de33607d66e"': True |
| product-create-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"name":"cc-038c286c20f8"': True |
| product-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains '"name":"cc-75f4883313df"': False |
| coupon-create-admin-only | BFLA | user1 |  | deny | violation | 200 | follow-up shows 'ccbf3629c628d4' stored on None: True |
| coupon-create-admin-only | BFLA | user2 |  | deny | violation | 200 | follow-up shows 'cc1621d6a1b243' stored on None: True |
| coupon-create-admin-only | BFLA | admin |  | allow | allowed | 200 | follow-up shows 'cc9ab9c96c56d9' stored on None: True |
| coupon-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | follow-up shows 'cc639751a7e8a6' stored on None: False |
