# Access-control report: crAPI

- Target: `http://127.0.0.1:8888`
- Policy: `policies/crapi-policy.yaml`
- Run at (UTC): run 4
- Test cases: 80; allowed: 18; enforced: 38; over-restricted: 2; violation: 22

## Findings

### 1. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user2`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/16ce9d30-f033-4a39-a4a1-319c0ddc588a/location` returned HTTP 200
- Confirmed by: response contains 'cc3b01b535@example.com': True
- Response excerpt: `{"carId":"16ce9d30-f033-4a39-a4a1-319c0ddc588a","vehicleLocation":{"id":3,"latitude":"37.746880","longitude":"-84.301460"},"fullName":"cc3b01b535","email":"cc3b`

### 2. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/16ce9d30-f033-4a39-a4a1-319c0ddc588a/location` returned HTTP 200
- Confirmed by: response contains 'cc3b01b535@example.com': True
- Response excerpt: `{"carId":"16ce9d30-f033-4a39-a4a1-319c0ddc588a","vehicleLocation":{"id":3,"latitude":"37.746880","longitude":"-84.301460"},"fullName":"cc3b01b535","email":"cc3b`

### 3. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user1`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/86b68e3f-3aa7-47d4-a395-e615c1a07ec5/location` returned HTTP 200
- Confirmed by: response contains 'cc301aa210@example.com': True
- Response excerpt: `{"carId":"86b68e3f-3aa7-47d4-a395-e615c1a07ec5","vehicleLocation":{"id":5,"latitude":"37.406769","longitude":"-94.705528"},"fullName":"cc301aa210","email":"cc30`

### 4. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/86b68e3f-3aa7-47d4-a395-e615c1a07ec5/location` returned HTTP 200
- Confirmed by: response contains 'cc301aa210@example.com': True
- Response excerpt: `{"carId":"86b68e3f-3aa7-47d4-a395-e615c1a07ec5","vehicleLocation":{"id":5,"latitude":"37.406769","longitude":"-94.705528"},"fullName":"cc301aa210","email":"cc30`

### 5. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=41` returned HTTP 200
- Confirmed by: response contains 'cc-7d961847117a': True
- Response excerpt: `{"id":41,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":105,"vin":"1L1T5XU9838P2U3FG","owner":{"`

### 6. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=42` returned HTTP 200
- Confirmed by: response contains 'cc-f0713c04f191': True
- Response excerpt: `{"id":42,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":105,"vin":"1L1T5XU9838P2U3FG","owner":{"`

### 7. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=44` returned HTTP 200
- Confirmed by: response contains 'cc-0db54b1e93ea': True
- Response excerpt: `{"id":44,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":106,"vin":"M5JYATPC98TJ7YBNC","owner":{"`

### 8. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=46` returned HTTP 200
- Confirmed by: response contains 'cc-7bb5991f56b7': True
- Response excerpt: `{"id":46,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":106,"vin":"M5JYATPC98TJ7YBNC","owner":{"`

### 9. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/104` returned HTTP 200
- Confirmed by: response contains 'cc303c4ce7@example.com': True
- Response excerpt: `{"order":{"id":104,"user":{"email":"cc303c4ce7@example.com","number":"7427841349"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 10. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/105` returned HTTP 200
- Confirmed by: response contains 'cc303c4ce7@example.com': True
- Response excerpt: `{"order":{"id":105,"user":{"email":"cc303c4ce7@example.com","number":"7427841349"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 11. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/106` returned HTTP 200
- Confirmed by: response contains 'cc303c4ce7@example.com': True
- Response excerpt: `{"order":{"id":106,"user":{"email":"cc303c4ce7@example.com","number":"7427841349"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 12. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/107` returned HTTP 200
- Confirmed by: response contains 'cc0da213ed@example.com': True
- Response excerpt: `{"order":{"id":107,"user":{"email":"cc0da213ed@example.com","number":"7644826730"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 13. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/109` returned HTTP 200
- Confirmed by: response contains 'cc0da213ed@example.com': True
- Response excerpt: `{"order":{"id":109,"user":{"email":"cc0da213ed@example.com","number":"7644826730"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 14. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/110` returned HTTP 200
- Confirmed by: response contains 'cc0da213ed@example.com': True
- Response excerpt: `{"order":{"id":110,"user":{"email":"cc0da213ed@example.com","number":"7644826730"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 15. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user1`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/53` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-c3768efa9e6a': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 16. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user2`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/54` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-f02d2902c792': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 17. BFLA: workshop-users-admin-only

- Policy: Only administrators may list every user of the workshop with their credit.
- Caller: `user1`
- Request: `GET /workshop/api/management/users/all` returned HTTP 200
- Confirmed by: response contains 'available_credit': True
- Response excerpt: `{"users":[{"user":{"email":"adam007@example.com","number":"9876895423"},"available_credit":100.0},{"user":{"email":"pogba006@example.com","number":"9876570006"}`

### 18. BFLA: workshop-users-admin-only

- Policy: Only administrators may list every user of the workshop with their credit.
- Caller: `user2`
- Request: `GET /workshop/api/management/users/all` returned HTTP 200
- Confirmed by: response contains 'available_credit': True
- Response excerpt: `{"users":[{"user":{"email":"adam007@example.com","number":"9876895423"},"available_credit":100.0},{"user":{"email":"pogba006@example.com","number":"9876570006"}`

### 19. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user1`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-5c290c6cbac6"': True
- Response excerpt: `{"id":15,"name":"cc-5c290c6cbac6","price":"1.00","image_url":"images/seat.svg"}`

### 20. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user2`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-ad23a3e8d2d2"': True
- Response excerpt: `{"id":16,"name":"cc-ad23a3e8d2d2","price":"1.00","image_url":"images/seat.svg"}`

### 21. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user1`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'ccc4178bfabe96' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

### 22. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user2`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc568cb6f6fca0' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| vehicle-location-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc3b01b535@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc3b01b535@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc3b01b535@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc3b01b535@example.com': False |
| vehicle-location-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc301aa210@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc301aa210@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc301aa210@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc301aa210@example.com': False |
| service-report-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-52bf1c994ed1': True |
| service-report-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc-7d961847117a': True |
| service-report-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc-f0713c04f191': True |
| service-report-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-3275730acc05': False |
| service-report-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc-0db54b1e93ea': True |
| service-report-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-26e9ca250c5d': True |
| service-report-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc-7bb5991f56b7': True |
| service-report-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-f8b00a49bfd4': False |
| video-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-bbbcc009b0a7': True |
| video-read-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | response contains 'cc-d76f6995ee47': False |
| video-read-owner-only | BOLA | admin | user1 | deny | enforced | 404 | response contains 'cc-4e8e8eb5927b': False |
| video-read-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-51adb96f1066': False |
| video-read-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | response contains 'cc-bca89a42c171': False |
| video-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-bafefd0b91c4': True |
| video-read-owner-only | BOLA | admin | user2 | deny | enforced | 404 | response contains 'cc-168ead83fd79': False |
| video-read-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-b845675b7205': False |
| video-rename-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows 'cc-a11a9b347586' stored on 49: True |
| video-rename-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up shows 'cc-7eb53f3fc74d' stored on 49: False |
| video-rename-owner-only | BOLA | admin | user1 | deny | enforced | 200 | follow-up shows 'cc-df95a9caf8b0' stored on 49: False |
| video-rename-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows 'cc-59f77a698012' stored on 49: False |
| video-rename-owner-only | BOLA | user1 | user2 | deny | enforced | 200 | follow-up shows 'cc-d8daf3c78208' stored on 50: False |
| video-rename-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows 'cc-1760d21e52eb' stored on 50: True |
| video-rename-owner-only | BOLA | admin | user2 | deny | enforced | 200 | follow-up shows 'cc-70f8fd7eb75b' stored on 50: False |
| video-rename-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows 'cc-d5f9560a1dca' stored on 50: False |
| video-delete-owner-only | BOLA | user1 | user1 | allow | over-restricted | 404 | follow-up no longer shows 'cc-b18455e2abc2': False |
| video-delete-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-1b7bb8a703ee': False |
| video-delete-owner-only | BOLA | admin | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-52f45e601795': False |
| video-delete-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-206415aab318': False |
| video-delete-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-7855dca48042': False |
| video-delete-owner-only | BOLA | user2 | user2 | allow | over-restricted | 404 | follow-up no longer shows 'cc-b3140e0ce490': False |
| video-delete-owner-only | BOLA | admin | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-3d1b6f3d9b53': False |
| video-delete-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up no longer shows 'cc-413bbb087854': False |
| order-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc303c4ce7@example.com': True |
| order-read-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc303c4ce7@example.com': True |
| order-read-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc303c4ce7@example.com': True |
| order-read-owner-only | BOLA | anonymous | user1 | deny | violation | 200 | response contains 'cc303c4ce7@example.com': True |
| order-read-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc0da213ed@example.com': True |
| order-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc0da213ed@example.com': True |
| order-read-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc0da213ed@example.com': True |
| order-read-owner-only | BOLA | anonymous | user2 | deny | violation | 200 | response contains 'cc0da213ed@example.com': True |
| order-update-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"quantity":49' stored on 111: True |
| order-update-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"quantity":99' stored on 112: False |
| order-update-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"quantity":66' stored on 113: False |
| order-update-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"quantity":56' stored on 114: False |
| order-update-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"quantity":24' stored on 115: False |
| order-update-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"quantity":14' stored on 116: True |
| order-update-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"quantity":73' stored on 117: False |
| order-update-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"quantity":89' stored on 118: False |
| order-return-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 119: True |
| order-return-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 120: False |
| order-return-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 121: False |
| order-return-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 122: False |
| order-return-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 123: False |
| order-return-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 124: True |
| order-return-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 125: False |
| order-return-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 126: False |
| admin-video-delete-admin-only | BFLA | user1 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-c3768efa9e6a': True |
| admin-video-delete-admin-only | BFLA | user2 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-f02d2902c792': True |
| admin-video-delete-admin-only | BFLA | admin | user1 | allow | allowed | 200 | follow-up no longer shows 'cc-e3f08c936235': True |
| admin-video-delete-admin-only | BFLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-0a09972eff6d': False |
| workshop-users-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains 'available_credit': False |
| product-create-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains '"name":"cc-5c290c6cbac6"': True |
| product-create-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains '"name":"cc-ad23a3e8d2d2"': True |
| product-create-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"name":"cc-db0fe488c83a"': True |
| product-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains '"name":"cc-11f8e7c6722f"': False |
| coupon-create-admin-only | BFLA | user1 |  | deny | violation | 200 | follow-up shows 'ccc4178bfabe96' stored on None: True |
| coupon-create-admin-only | BFLA | user2 |  | deny | violation | 200 | follow-up shows 'cc568cb6f6fca0' stored on None: True |
| coupon-create-admin-only | BFLA | admin |  | allow | allowed | 200 | follow-up shows 'ccf1c06f0ffdf2' stored on None: True |
| coupon-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | follow-up shows 'cc4c4f591b844c' stored on None: False |
