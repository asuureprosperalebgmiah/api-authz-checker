# Access-control report: crAPI

- Target: `http://127.0.0.1:8888`
- Policy: ``
- Run at (UTC): crapi-14
- Test cases: 80; allowed: 18; enforced: 34; over-restricted: 2; violation: 26

## Findings

### 1. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user2`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/c124b9dd-0518-49e2-a4b0-2ea7f5306716/location` returned HTTP 200
- Confirmed by: response contains 'cc7e50e74b@example.com': True
- Response excerpt: `{"carId":"c124b9dd-0518-49e2-a4b0-2ea7f5306716","vehicleLocation":{"id":3,"latitude":"37.746880","longitude":"-84.301460"},"fullName":"cc7e50e74b","email":"cc7e`

### 2. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/c124b9dd-0518-49e2-a4b0-2ea7f5306716/location` returned HTTP 200
- Confirmed by: response contains 'cc7e50e74b@example.com': True
- Response excerpt: `{"carId":"c124b9dd-0518-49e2-a4b0-2ea7f5306716","vehicleLocation":{"id":3,"latitude":"37.746880","longitude":"-84.301460"},"fullName":"cc7e50e74b","email":"cc7e`

### 3. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user1`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/b1294d51-2d5b-45fe-a2ae-c94f4f12c5da/location` returned HTTP 200
- Confirmed by: response contains 'cc6ef1e247@example.com': True
- Response excerpt: `{"carId":"b1294d51-2d5b-45fe-a2ae-c94f4f12c5da","vehicleLocation":{"id":3,"latitude":"37.746880","longitude":"-84.301460"},"fullName":"cc6ef1e247","email":"cc6e`

### 4. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/b1294d51-2d5b-45fe-a2ae-c94f4f12c5da/location` returned HTTP 200
- Confirmed by: response contains 'cc6ef1e247@example.com': True
- Response excerpt: `{"carId":"b1294d51-2d5b-45fe-a2ae-c94f4f12c5da","vehicleLocation":{"id":3,"latitude":"37.746880","longitude":"-84.301460"},"fullName":"cc6ef1e247","email":"cc6e`

### 5. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=193` returned HTTP 200
- Confirmed by: response contains 'cc-b18acf123b59': True
- Response excerpt: `{"id":193,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":562,"vin":"9THA742818R44PGPH","owner":{`

### 6. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=194` returned HTTP 200
- Confirmed by: response contains 'cc-17bde4e2b17a': True
- Response excerpt: `{"id":194,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":562,"vin":"9THA742818R44PGPH","owner":{`

### 7. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=196` returned HTTP 200
- Confirmed by: response contains 'cc-9d504d1eca4a': True
- Response excerpt: `{"id":196,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":563,"vin":"9A29AY3941430W7NF","owner":{`

### 8. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=198` returned HTTP 200
- Confirmed by: response contains 'cc-520e752e14ba': True
- Response excerpt: `{"id":198,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":563,"vin":"9A29AY3941430W7NF","owner":{`

### 9. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/512` returned HTTP 200
- Confirmed by: response contains 'cc3319a8bb@example.com': True
- Response excerpt: `{"order":{"id":512,"user":{"email":"cc3319a8bb@example.com","number":"7529812029"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 10. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/513` returned HTTP 200
- Confirmed by: response contains 'cc3319a8bb@example.com': True
- Response excerpt: `{"order":{"id":513,"user":{"email":"cc3319a8bb@example.com","number":"7529812029"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 11. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/514` returned HTTP 200
- Confirmed by: response contains 'cc3319a8bb@example.com': True
- Response excerpt: `{"order":{"id":514,"user":{"email":"cc3319a8bb@example.com","number":"7529812029"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 12. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/515` returned HTTP 200
- Confirmed by: response contains 'ccd60296c2@example.com': True
- Response excerpt: `{"order":{"id":515,"user":{"email":"ccd60296c2@example.com","number":"7489933375"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 13. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/517` returned HTTP 200
- Confirmed by: response contains 'ccd60296c2@example.com': True
- Response excerpt: `{"order":{"id":517,"user":{"email":"ccd60296c2@example.com","number":"7489933375"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 14. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/518` returned HTTP 200
- Confirmed by: response contains 'ccd60296c2@example.com': True
- Response excerpt: `{"order":{"id":518,"user":{"email":"ccd60296c2@example.com","number":"7489933375"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 15. BOLA: order-return-owner-only

- Policy: A user may return an order only if they placed it.
- Caller: `user2`; object owner: `user1`
- Request: `POST /workshop/api/shop/orders/return_order?order_id=528` returned HTTP 200
- Confirmed by: follow-up shows '"status":"return pending"' stored on 528: True
- Response excerpt: `{"message":"Please use the following QR code to return your order to a UPS store!","qr_code_url":"http://127.0.0.1:8888/workshop/api/shop/return_qr_code","order`

### 16. BOLA: order-return-owner-only

- Policy: A user may return an order only if they placed it.
- Caller: `admin`; object owner: `user1`
- Request: `POST /workshop/api/shop/orders/return_order?order_id=529` returned HTTP 200
- Confirmed by: follow-up shows '"status":"return pending"' stored on 529: True
- Response excerpt: `{"message":"Please use the following QR code to return your order to a UPS store!","qr_code_url":"http://127.0.0.1:8888/workshop/api/shop/return_qr_code","order`

### 17. BOLA: order-return-owner-only

- Policy: A user may return an order only if they placed it.
- Caller: `user1`; object owner: `user2`
- Request: `POST /workshop/api/shop/orders/return_order?order_id=531` returned HTTP 200
- Confirmed by: follow-up shows '"status":"return pending"' stored on 531: True
- Response excerpt: `{"message":"Please use the following QR code to return your order to a UPS store!","qr_code_url":"http://127.0.0.1:8888/workshop/api/shop/return_qr_code","order`

### 18. BOLA: order-return-owner-only

- Policy: A user may return an order only if they placed it.
- Caller: `admin`; object owner: `user2`
- Request: `POST /workshop/api/shop/orders/return_order?order_id=533` returned HTTP 200
- Confirmed by: follow-up shows '"status":"return pending"' stored on 533: True
- Response excerpt: `{"message":"Please use the following QR code to return your order to a UPS store!","qr_code_url":"http://127.0.0.1:8888/workshop/api/shop/return_qr_code","order`

### 19. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user1`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/278` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-f8dd0221c304': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 20. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user2`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/279` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-b6eaf65f23a3': True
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
- Confirmed by: response contains '"name":"cc-42e27f99e325"': True
- Response excerpt: `{"id":69,"name":"cc-42e27f99e325","price":"1.00","image_url":"images/seat.svg"}`

### 24. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user2`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-071f2aab9377"': True
- Response excerpt: `{"id":70,"name":"cc-071f2aab9377","price":"1.00","image_url":"images/seat.svg"}`

### 25. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user1`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc092673e704cf' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

### 26. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user2`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'ccc74366a5ecf0' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| vehicle-location-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc7e50e74b@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc7e50e74b@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc7e50e74b@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc7e50e74b@example.com': False |
| vehicle-location-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc6ef1e247@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc6ef1e247@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc6ef1e247@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc6ef1e247@example.com': False |
| service-report-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-4bb4dd4745ac': True |
| service-report-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc-b18acf123b59': True |
| service-report-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc-17bde4e2b17a': True |
| service-report-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-094f477f4402': False |
| service-report-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc-9d504d1eca4a': True |
| service-report-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-a2042a65ce1f': True |
| service-report-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc-520e752e14ba': True |
| service-report-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-c89ca1ee7c55': False |
| video-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-6815fc7e3fb0': True |
| video-read-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | response contains 'cc-c9dbd849a536': False |
| video-read-owner-only | BOLA | admin | user1 | deny | enforced | 404 | response contains 'cc-f36892f552be': False |
| video-read-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-7d4374a9738a': False |
| video-read-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | response contains 'cc-329ff0dcae34': False |
| video-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-cfc9d9579abd': True |
| video-read-owner-only | BOLA | admin | user2 | deny | enforced | 404 | response contains 'cc-59349a10abc6': False |
| video-read-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-843d6136a313': False |
| video-rename-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows 'cc-28261357ce9a' stored on 274: True |
| video-rename-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up shows 'cc-a4f7d423383d' stored on 274: False |
| video-rename-owner-only | BOLA | admin | user1 | deny | enforced | 200 | follow-up shows 'cc-476ba400af3b' stored on 274: False |
| video-rename-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows 'cc-dbb33686f6b0' stored on 274: False |
| video-rename-owner-only | BOLA | user1 | user2 | deny | enforced | 200 | follow-up shows 'cc-dbaeecef5f1c' stored on 275: False |
| video-rename-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows 'cc-abe61d282a5b' stored on 275: True |
| video-rename-owner-only | BOLA | admin | user2 | deny | enforced | 200 | follow-up shows 'cc-7a4394c3bd98' stored on 275: False |
| video-rename-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows 'cc-d8a54ccbbb80' stored on 275: False |
| video-delete-owner-only | BOLA | user1 | user1 | allow | over-restricted | 404 | follow-up no longer shows 'cc-4054b48ceed5': False |
| video-delete-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-9c287937937e': False |
| video-delete-owner-only | BOLA | admin | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-388b5b9dbf85': False |
| video-delete-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-8854998b2e37': False |
| video-delete-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-bded2eff1b0c': False |
| video-delete-owner-only | BOLA | user2 | user2 | allow | over-restricted | 404 | follow-up no longer shows 'cc-0c5ce14de3ed': False |
| video-delete-owner-only | BOLA | admin | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-e6d4128d8f77': False |
| video-delete-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up no longer shows 'cc-1e306a57fed2': False |
| order-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc3319a8bb@example.com': True |
| order-read-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc3319a8bb@example.com': True |
| order-read-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc3319a8bb@example.com': True |
| order-read-owner-only | BOLA | anonymous | user1 | deny | violation | 200 | response contains 'cc3319a8bb@example.com': True |
| order-read-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'ccd60296c2@example.com': True |
| order-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'ccd60296c2@example.com': True |
| order-read-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'ccd60296c2@example.com': True |
| order-read-owner-only | BOLA | anonymous | user2 | deny | violation | 200 | response contains 'ccd60296c2@example.com': True |
| order-update-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"quantity":34' stored on 519: True |
| order-update-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"quantity":65' stored on 520: False |
| order-update-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"quantity":28' stored on 521: False |
| order-update-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"quantity":74' stored on 522: False |
| order-update-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"quantity":44' stored on 523: False |
| order-update-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"quantity":86' stored on 524: True |
| order-update-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"quantity":55' stored on 525: False |
| order-update-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"quantity":61' stored on 526: False |
| order-return-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 527: True |
| order-return-owner-only | BOLA | user2 | user1 | deny | violation | 200 | follow-up shows '"status":"return pending"' stored on 528: True |
| order-return-owner-only | BOLA | admin | user1 | deny | violation | 200 | follow-up shows '"status":"return pending"' stored on 529: True |
| order-return-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 530: False |
| order-return-owner-only | BOLA | user1 | user2 | deny | violation | 200 | follow-up shows '"status":"return pending"' stored on 531: True |
| order-return-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 532: True |
| order-return-owner-only | BOLA | admin | user2 | deny | violation | 200 | follow-up shows '"status":"return pending"' stored on 533: True |
| order-return-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 534: False |
| admin-video-delete-admin-only | BFLA | user1 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-f8dd0221c304': True |
| admin-video-delete-admin-only | BFLA | user2 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-b6eaf65f23a3': True |
| admin-video-delete-admin-only | BFLA | admin | user1 | allow | allowed | 200 | follow-up no longer shows 'cc-c5a365a99218': True |
| admin-video-delete-admin-only | BFLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-0ed20abffdee': False |
| workshop-users-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains 'available_credit': False |
| product-create-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains '"name":"cc-42e27f99e325"': True |
| product-create-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains '"name":"cc-071f2aab9377"': True |
| product-create-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"name":"cc-3884965ee77d"': True |
| product-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains '"name":"cc-d1b74205fa0a"': False |
| coupon-create-admin-only | BFLA | user1 |  | deny | violation | 200 | follow-up shows 'cc092673e704cf' stored on None: True |
| coupon-create-admin-only | BFLA | user2 |  | deny | violation | 200 | follow-up shows 'ccc74366a5ecf0' stored on None: True |
| coupon-create-admin-only | BFLA | admin |  | allow | allowed | 200 | follow-up shows 'ccdd5aa61de39b' stored on None: True |
| coupon-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | follow-up shows 'ccf8970579d6ae' stored on None: False |
