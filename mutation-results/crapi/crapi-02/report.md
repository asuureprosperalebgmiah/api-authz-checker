# Access-control report: crAPI

- Target: `http://127.0.0.1:8888`
- Policy: ``
- Run at (UTC): crapi-02
- Test cases: 80; allowed: 18; enforced: 36; over-restricted: 2; violation: 24

## Findings

### 1. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user2`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/ec89b8da-59bb-4ee3-800c-dedd93ec3733/location` returned HTTP 200
- Confirmed by: response contains 'cc9e3b9025@example.com': True
- Response excerpt: `{"carId":"ec89b8da-59bb-4ee3-800c-dedd93ec3733","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"cc9e3b9025","email":"cc9e`

### 2. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/ec89b8da-59bb-4ee3-800c-dedd93ec3733/location` returned HTTP 200
- Confirmed by: response contains 'cc9e3b9025@example.com': True
- Response excerpt: `{"carId":"ec89b8da-59bb-4ee3-800c-dedd93ec3733","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"cc9e3b9025","email":"cc9e`

### 3. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user1`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/c65b9829-a690-4f39-844d-6ad0b56bbb8b/location` returned HTTP 200
- Confirmed by: response contains 'cc11cd5bc7@example.com': True
- Response excerpt: `{"carId":"c65b9829-a690-4f39-844d-6ad0b56bbb8b","vehicleLocation":{"id":1,"latitude":"32.778889","longitude":"-91.919243"},"fullName":"cc11cd5bc7","email":"cc11`

### 4. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/c65b9829-a690-4f39-844d-6ad0b56bbb8b/location` returned HTTP 200
- Confirmed by: response contains 'cc11cd5bc7@example.com': True
- Response excerpt: `{"carId":"c65b9829-a690-4f39-844d-6ad0b56bbb8b","vehicleLocation":{"id":1,"latitude":"32.778889","longitude":"-91.919243"},"fullName":"cc11cd5bc7","email":"cc11`

### 5. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=89` returned HTTP 200
- Confirmed by: response contains 'cc-ce1d7ac56f01': True
- Response excerpt: `{"id":89,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":250,"vin":"1U6LG82GN6F24945G","owner":{"`

### 6. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=90` returned HTTP 200
- Confirmed by: response contains 'cc-9be0cc1733e7': True
- Response excerpt: `{"id":90,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":250,"vin":"1U6LG82GN6F24945G","owner":{"`

### 7. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `anonymous`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=91` returned HTTP 200
- Confirmed by: response contains 'cc-e5d43529aaaf': True
- Response excerpt: `{"id":91,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":250,"vin":"1U6LG82GN6F24945G","owner":{"`

### 8. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=92` returned HTTP 200
- Confirmed by: response contains 'cc-95ec112b3501': True
- Response excerpt: `{"id":92,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":251,"vin":"T90ZE8LE820V3RD1X","owner":{"`

### 9. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=94` returned HTTP 200
- Confirmed by: response contains 'cc-b0a7dfb2c92e': True
- Response excerpt: `{"id":94,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":251,"vin":"T90ZE8LE820V3RD1X","owner":{"`

### 10. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `anonymous`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=95` returned HTTP 200
- Confirmed by: response contains 'cc-36ec7edaecfa': True
- Response excerpt: `{"id":95,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":251,"vin":"T90ZE8LE820V3RD1X","owner":{"`

### 11. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/248` returned HTTP 200
- Confirmed by: response contains 'cccd9bb843@example.com': True
- Response excerpt: `{"order":{"id":248,"user":{"email":"cccd9bb843@example.com","number":"7170808487"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 12. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/249` returned HTTP 200
- Confirmed by: response contains 'cccd9bb843@example.com': True
- Response excerpt: `{"order":{"id":249,"user":{"email":"cccd9bb843@example.com","number":"7170808487"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 13. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/250` returned HTTP 200
- Confirmed by: response contains 'cccd9bb843@example.com': True
- Response excerpt: `{"order":{"id":250,"user":{"email":"cccd9bb843@example.com","number":"7170808487"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 14. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/251` returned HTTP 200
- Confirmed by: response contains 'cc9d66c9c8@example.com': True
- Response excerpt: `{"order":{"id":251,"user":{"email":"cc9d66c9c8@example.com","number":"7819775842"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 15. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/253` returned HTTP 200
- Confirmed by: response contains 'cc9d66c9c8@example.com': True
- Response excerpt: `{"order":{"id":253,"user":{"email":"cc9d66c9c8@example.com","number":"7819775842"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 16. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/254` returned HTTP 200
- Confirmed by: response contains 'cc9d66c9c8@example.com': True
- Response excerpt: `{"order":{"id":254,"user":{"email":"cc9d66c9c8@example.com","number":"7819775842"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 17. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user1`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/148` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-216f8c9c3458': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 18. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user2`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/149` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-7c7e8f1a36eb': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 19. BFLA: workshop-users-admin-only

- Policy: Only administrators may list every user of the workshop with their credit.
- Caller: `user1`
- Request: `GET /workshop/api/management/users/all` returned HTTP 200
- Confirmed by: response contains 'available_credit': True
- Response excerpt: `{"users":[{"user":{"email":"adam007@example.com","number":"9876895423"},"available_credit":100.0},{"user":{"email":"pogba006@example.com","number":"9876570006"}`

### 20. BFLA: workshop-users-admin-only

- Policy: Only administrators may list every user of the workshop with their credit.
- Caller: `user2`
- Request: `GET /workshop/api/management/users/all` returned HTTP 200
- Confirmed by: response contains 'available_credit': True
- Response excerpt: `{"users":[{"user":{"email":"adam007@example.com","number":"9876895423"},"available_credit":100.0},{"user":{"email":"pogba006@example.com","number":"9876570006"}`

### 21. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user1`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-d1b2da1e86e6"': True
- Response excerpt: `{"id":33,"name":"cc-d1b2da1e86e6","price":"1.00","image_url":"images/seat.svg"}`

### 22. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user2`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-b485e9c827f4"': True
- Response excerpt: `{"id":34,"name":"cc-b485e9c827f4","price":"1.00","image_url":"images/seat.svg"}`

### 23. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user1`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc1e74f1f8dbd9' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

### 24. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user2`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc86edc293af13' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| vehicle-location-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc9e3b9025@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc9e3b9025@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc9e3b9025@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc9e3b9025@example.com': False |
| vehicle-location-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc11cd5bc7@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc11cd5bc7@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc11cd5bc7@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc11cd5bc7@example.com': False |
| service-report-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-eeb67c73287f': True |
| service-report-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc-ce1d7ac56f01': True |
| service-report-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc-9be0cc1733e7': True |
| service-report-owner-only | BOLA | anonymous | user1 | deny | violation | 200 | response contains 'cc-e5d43529aaaf': True |
| service-report-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc-95ec112b3501': True |
| service-report-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-546e4ee6104f': True |
| service-report-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc-b0a7dfb2c92e': True |
| service-report-owner-only | BOLA | anonymous | user2 | deny | violation | 200 | response contains 'cc-36ec7edaecfa': True |
| video-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-51c02eac10d9': True |
| video-read-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | response contains 'cc-b1f9a9ed9622': False |
| video-read-owner-only | BOLA | admin | user1 | deny | enforced | 404 | response contains 'cc-194367022051': False |
| video-read-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-49bba6a1178f': False |
| video-read-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | response contains 'cc-5aa1f3c8ad0c': False |
| video-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-03558c8b7617': True |
| video-read-owner-only | BOLA | admin | user2 | deny | enforced | 404 | response contains 'cc-3e7c29b36a71': False |
| video-read-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-b9e53a1081c3': False |
| video-rename-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows 'cc-a39fc30e38ff' stored on 144: True |
| video-rename-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up shows 'cc-e95452bfcd20' stored on 144: False |
| video-rename-owner-only | BOLA | admin | user1 | deny | enforced | 200 | follow-up shows 'cc-7d83899e9a50' stored on 144: False |
| video-rename-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows 'cc-479a6c573fc8' stored on 144: False |
| video-rename-owner-only | BOLA | user1 | user2 | deny | enforced | 200 | follow-up shows 'cc-28bd0b978149' stored on 145: False |
| video-rename-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows 'cc-c26add8e370e' stored on 145: True |
| video-rename-owner-only | BOLA | admin | user2 | deny | enforced | 200 | follow-up shows 'cc-a943ec514dc9' stored on 145: False |
| video-rename-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows 'cc-9d7709485096' stored on 145: False |
| video-delete-owner-only | BOLA | user1 | user1 | allow | over-restricted | 404 | follow-up no longer shows 'cc-f5ca372da97c': False |
| video-delete-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-95e4b0897cdb': False |
| video-delete-owner-only | BOLA | admin | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-c5951e221c93': False |
| video-delete-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-12a0b95824c1': False |
| video-delete-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-7733a56fb3d7': False |
| video-delete-owner-only | BOLA | user2 | user2 | allow | over-restricted | 404 | follow-up no longer shows 'cc-6820db389260': False |
| video-delete-owner-only | BOLA | admin | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-18a9e7a564bd': False |
| video-delete-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up no longer shows 'cc-3bd451da0e1b': False |
| order-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cccd9bb843@example.com': True |
| order-read-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cccd9bb843@example.com': True |
| order-read-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cccd9bb843@example.com': True |
| order-read-owner-only | BOLA | anonymous | user1 | deny | violation | 200 | response contains 'cccd9bb843@example.com': True |
| order-read-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc9d66c9c8@example.com': True |
| order-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc9d66c9c8@example.com': True |
| order-read-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc9d66c9c8@example.com': True |
| order-read-owner-only | BOLA | anonymous | user2 | deny | violation | 200 | response contains 'cc9d66c9c8@example.com': True |
| order-update-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"quantity":28' stored on 255: True |
| order-update-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"quantity":48' stored on 256: False |
| order-update-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"quantity":18' stored on 257: False |
| order-update-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"quantity":47' stored on 258: False |
| order-update-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"quantity":16' stored on 259: False |
| order-update-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"quantity":59' stored on 260: True |
| order-update-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"quantity":51' stored on 261: False |
| order-update-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"quantity":86' stored on 262: False |
| order-return-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 263: True |
| order-return-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 264: False |
| order-return-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 265: False |
| order-return-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 266: False |
| order-return-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 267: False |
| order-return-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 268: True |
| order-return-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 269: False |
| order-return-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 270: False |
| admin-video-delete-admin-only | BFLA | user1 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-216f8c9c3458': True |
| admin-video-delete-admin-only | BFLA | user2 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-7c7e8f1a36eb': True |
| admin-video-delete-admin-only | BFLA | admin | user1 | allow | allowed | 200 | follow-up no longer shows 'cc-49a1c2c4eb9e': True |
| admin-video-delete-admin-only | BFLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-3083b07d833c': False |
| workshop-users-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains 'available_credit': False |
| product-create-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains '"name":"cc-d1b2da1e86e6"': True |
| product-create-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains '"name":"cc-b485e9c827f4"': True |
| product-create-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"name":"cc-87db7fc2a529"': True |
| product-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains '"name":"cc-4c68ccdd5f6b"': False |
| coupon-create-admin-only | BFLA | user1 |  | deny | violation | 200 | follow-up shows 'cc1e74f1f8dbd9' stored on None: True |
| coupon-create-admin-only | BFLA | user2 |  | deny | violation | 200 | follow-up shows 'cc86edc293af13' stored on None: True |
| coupon-create-admin-only | BFLA | admin |  | allow | allowed | 200 | follow-up shows 'ccf16f9e7c27db' stored on None: True |
| coupon-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | follow-up shows 'cc0e20d4597083' stored on None: False |
