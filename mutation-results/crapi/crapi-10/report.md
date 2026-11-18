# Access-control report: crAPI

- Target: `http://127.0.0.1:8888`
- Policy: ``
- Run at (UTC): crapi-10
- Test cases: 80; allowed: 18; enforced: 34; over-restricted: 2; violation: 26

## Findings

### 1. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user2`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/f3370be8-3fbc-45c2-b24c-edf73db56c1f/location` returned HTTP 200
- Confirmed by: response contains 'ccd1ae24dd@example.com': True
- Response excerpt: `{"carId":"f3370be8-3fbc-45c2-b24c-edf73db56c1f","vehicleLocation":{"id":1,"latitude":"32.778889","longitude":"-91.919243"},"fullName":"ccd1ae24dd","email":"ccd1`

### 2. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/f3370be8-3fbc-45c2-b24c-edf73db56c1f/location` returned HTTP 200
- Confirmed by: response contains 'ccd1ae24dd@example.com': True
- Response excerpt: `{"carId":"f3370be8-3fbc-45c2-b24c-edf73db56c1f","vehicleLocation":{"id":1,"latitude":"32.778889","longitude":"-91.919243"},"fullName":"ccd1ae24dd","email":"ccd1`

### 3. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user1`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/a5a90aec-ef6f-4ffa-8177-19c095a2bd2b/location` returned HTTP 200
- Confirmed by: response contains 'cc8c96562b@example.com': True
- Response excerpt: `{"carId":"a5a90aec-ef6f-4ffa-8177-19c095a2bd2b","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"cc8c96562b","email":"cc8c`

### 4. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/a5a90aec-ef6f-4ffa-8177-19c095a2bd2b/location` returned HTTP 200
- Confirmed by: response contains 'cc8c96562b@example.com': True
- Response excerpt: `{"carId":"a5a90aec-ef6f-4ffa-8177-19c095a2bd2b","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"cc8c96562b","email":"cc8c`

### 5. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=161` returned HTTP 200
- Confirmed by: response contains 'cc-cc583362d9e7': True
- Response excerpt: `{"id":161,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":466,"vin":"8147V28P3R6AM7EWR","owner":{`

### 6. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=162` returned HTTP 200
- Confirmed by: response contains 'cc-31cf3ef8f035': True
- Response excerpt: `{"id":162,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":466,"vin":"8147V28P3R6AM7EWR","owner":{`

### 7. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=164` returned HTTP 200
- Confirmed by: response contains 'cc-b49c9c83b70d': True
- Response excerpt: `{"id":164,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":467,"vin":"B1285H1942FST8W1B","owner":{`

### 8. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=166` returned HTTP 200
- Confirmed by: response contains 'cc-d337489ebc9a': True
- Response excerpt: `{"id":166,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":467,"vin":"B1285H1942FST8W1B","owner":{`

### 9. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/416` returned HTTP 200
- Confirmed by: response contains 'ccb497c331@example.com': True
- Response excerpt: `{"order":{"id":416,"user":{"email":"ccb497c331@example.com","number":"7075508980"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 10. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/417` returned HTTP 200
- Confirmed by: response contains 'ccb497c331@example.com': True
- Response excerpt: `{"order":{"id":417,"user":{"email":"ccb497c331@example.com","number":"7075508980"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 11. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/418` returned HTTP 200
- Confirmed by: response contains 'ccb497c331@example.com': True
- Response excerpt: `{"order":{"id":418,"user":{"email":"ccb497c331@example.com","number":"7075508980"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 12. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/419` returned HTTP 200
- Confirmed by: response contains 'cce31c6067@example.com': True
- Response excerpt: `{"order":{"id":419,"user":{"email":"cce31c6067@example.com","number":"7256152862"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 13. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/421` returned HTTP 200
- Confirmed by: response contains 'cce31c6067@example.com': True
- Response excerpt: `{"order":{"id":421,"user":{"email":"cce31c6067@example.com","number":"7256152862"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 14. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/422` returned HTTP 200
- Confirmed by: response contains 'cce31c6067@example.com': True
- Response excerpt: `{"order":{"id":422,"user":{"email":"cce31c6067@example.com","number":"7256152862"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 15. BOLA: order-update-owner-only

- Policy: A user may change an order only if they placed it.
- Caller: `user2`; object owner: `user1`
- Request: `PUT /workshop/api/shop/orders/424` returned HTTP 200
- Confirmed by: follow-up shows '"quantity":21' stored on 424: True
- Response excerpt: `{"orders":{"id":424,"user":{"email":"cc67528f76@example.com","number":"7409200503"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg`

### 16. BOLA: order-update-owner-only

- Policy: A user may change an order only if they placed it.
- Caller: `admin`; object owner: `user1`
- Request: `PUT /workshop/api/shop/orders/425` returned HTTP 200
- Confirmed by: follow-up shows '"quantity":94' stored on 425: True
- Response excerpt: `{"orders":{"id":425,"user":{"email":"cc67528f76@example.com","number":"7409200503"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg`

### 17. BOLA: order-update-owner-only

- Policy: A user may change an order only if they placed it.
- Caller: `user1`; object owner: `user2`
- Request: `PUT /workshop/api/shop/orders/427` returned HTTP 200
- Confirmed by: follow-up shows '"quantity":56' stored on 427: True
- Response excerpt: `{"orders":{"id":427,"user":{"email":"cc4cf4fb40@example.com","number":"7362769577"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg`

### 18. BOLA: order-update-owner-only

- Policy: A user may change an order only if they placed it.
- Caller: `admin`; object owner: `user2`
- Request: `PUT /workshop/api/shop/orders/429` returned HTTP 200
- Confirmed by: follow-up shows '"quantity":57' stored on 429: True
- Response excerpt: `{"orders":{"id":429,"user":{"email":"cc4cf4fb40@example.com","number":"7362769577"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg`

### 19. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user1`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/238` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-45cd5e966b4e': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 20. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user2`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/239` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-f793ef95f9cd': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 21. BFLA: workshop-users-admin-only

- Policy: Only administrators may list every user of the workshop with their credit.
- Caller: `user1`
- Request: `GET /workshop/api/management/users/all` returned HTTP 200
- Confirmed by: response contains 'available_credit': True
- Response excerpt: `{"users":[{"user":{"email":"adam007@example.com","number":"9876895423"},"available_credit":100.0},{"user":{"email":"pogba006@example.com","number":"9876570006"}`

### 22. BFLA: workshop-users-admin-only

- Policy: Only administrators may list every user of the workshop with their credit.
- Caller: `user2`
- Request: `GET /workshop/api/management/users/all` returned HTTP 200
- Confirmed by: response contains 'available_credit': True
- Response excerpt: `{"users":[{"user":{"email":"adam007@example.com","number":"9876895423"},"available_credit":100.0},{"user":{"email":"pogba006@example.com","number":"9876570006"}`

### 23. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user1`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-4b2daf701fa5"': True
- Response excerpt: `{"id":57,"name":"cc-4b2daf701fa5","price":"1.00","image_url":"images/seat.svg"}`

### 24. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user2`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-53170bab3cd8"': True
- Response excerpt: `{"id":58,"name":"cc-53170bab3cd8","price":"1.00","image_url":"images/seat.svg"}`

### 25. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user1`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc0e01940e838b' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

### 26. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user2`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'ccebd0762a6df2' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| vehicle-location-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'ccd1ae24dd@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'ccd1ae24dd@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'ccd1ae24dd@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'ccd1ae24dd@example.com': False |
| vehicle-location-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc8c96562b@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc8c96562b@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc8c96562b@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc8c96562b@example.com': False |
| service-report-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-bec1a4152278': True |
| service-report-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc-cc583362d9e7': True |
| service-report-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc-31cf3ef8f035': True |
| service-report-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-fb3f6ee36f7e': False |
| service-report-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc-b49c9c83b70d': True |
| service-report-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-76c110583bd1': True |
| service-report-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc-d337489ebc9a': True |
| service-report-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-58f59dcc4cae': False |
| video-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-ab3f5e5731e0': True |
| video-read-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | response contains 'cc-eee5812f7e5c': False |
| video-read-owner-only | BOLA | admin | user1 | deny | enforced | 404 | response contains 'cc-32b0e8b7db95': False |
| video-read-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-3ffda9f53ab8': False |
| video-read-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | response contains 'cc-8308751798d5': False |
| video-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-9729e0c730c1': True |
| video-read-owner-only | BOLA | admin | user2 | deny | enforced | 404 | response contains 'cc-1166bc90ab64': False |
| video-read-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-ff8499b10aa3': False |
| video-rename-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows 'cc-15736df6cc29' stored on 234: True |
| video-rename-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up shows 'cc-2bfb92a906f9' stored on 234: False |
| video-rename-owner-only | BOLA | admin | user1 | deny | enforced | 200 | follow-up shows 'cc-1edee3120fe5' stored on 234: False |
| video-rename-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows 'cc-896465b533a1' stored on 234: False |
| video-rename-owner-only | BOLA | user1 | user2 | deny | enforced | 200 | follow-up shows 'cc-6b7d99d5aa7d' stored on 235: False |
| video-rename-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows 'cc-a05658111477' stored on 235: True |
| video-rename-owner-only | BOLA | admin | user2 | deny | enforced | 200 | follow-up shows 'cc-b0b7e5095ee5' stored on 235: False |
| video-rename-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows 'cc-7e6f8933f7a6' stored on 235: False |
| video-delete-owner-only | BOLA | user1 | user1 | allow | over-restricted | 404 | follow-up no longer shows 'cc-653a3102e014': False |
| video-delete-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-9f4637b89d87': False |
| video-delete-owner-only | BOLA | admin | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-f97a8e19967d': False |
| video-delete-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-6c1a73ce4af0': False |
| video-delete-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-4e32130434ac': False |
| video-delete-owner-only | BOLA | user2 | user2 | allow | over-restricted | 404 | follow-up no longer shows 'cc-126ac30d2b1c': False |
| video-delete-owner-only | BOLA | admin | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-71665d1528e8': False |
| video-delete-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up no longer shows 'cc-3fd440c45d74': False |
| order-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'ccb497c331@example.com': True |
| order-read-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'ccb497c331@example.com': True |
| order-read-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'ccb497c331@example.com': True |
| order-read-owner-only | BOLA | anonymous | user1 | deny | violation | 200 | response contains 'ccb497c331@example.com': True |
| order-read-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cce31c6067@example.com': True |
| order-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cce31c6067@example.com': True |
| order-read-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cce31c6067@example.com': True |
| order-read-owner-only | BOLA | anonymous | user2 | deny | violation | 200 | response contains 'cce31c6067@example.com': True |
| order-update-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"quantity":63' stored on 423: True |
| order-update-owner-only | BOLA | user2 | user1 | deny | violation | 200 | follow-up shows '"quantity":21' stored on 424: True |
| order-update-owner-only | BOLA | admin | user1 | deny | violation | 200 | follow-up shows '"quantity":94' stored on 425: True |
| order-update-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"quantity":16' stored on 426: False |
| order-update-owner-only | BOLA | user1 | user2 | deny | violation | 200 | follow-up shows '"quantity":56' stored on 427: True |
| order-update-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"quantity":94' stored on 428: True |
| order-update-owner-only | BOLA | admin | user2 | deny | violation | 200 | follow-up shows '"quantity":57' stored on 429: True |
| order-update-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"quantity":52' stored on 430: False |
| order-return-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 431: True |
| order-return-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 432: False |
| order-return-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 433: False |
| order-return-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 434: False |
| order-return-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 435: False |
| order-return-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 436: True |
| order-return-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 437: False |
| order-return-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 438: False |
| admin-video-delete-admin-only | BFLA | user1 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-45cd5e966b4e': True |
| admin-video-delete-admin-only | BFLA | user2 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-f793ef95f9cd': True |
| admin-video-delete-admin-only | BFLA | admin | user1 | allow | allowed | 200 | follow-up no longer shows 'cc-e764b6e98a12': True |
| admin-video-delete-admin-only | BFLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-686d34d64225': False |
| workshop-users-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains 'available_credit': False |
| product-create-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains '"name":"cc-4b2daf701fa5"': True |
| product-create-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains '"name":"cc-53170bab3cd8"': True |
| product-create-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"name":"cc-341f8a912122"': True |
| product-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains '"name":"cc-9816da1ee53d"': False |
| coupon-create-admin-only | BFLA | user1 |  | deny | violation | 200 | follow-up shows 'cc0e01940e838b' stored on None: True |
| coupon-create-admin-only | BFLA | user2 |  | deny | violation | 200 | follow-up shows 'ccebd0762a6df2' stored on None: True |
| coupon-create-admin-only | BFLA | admin |  | allow | allowed | 200 | follow-up shows 'ccb932466ce87e' stored on None: True |
| coupon-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | follow-up shows 'ccab4c67e47617' stored on None: False |
