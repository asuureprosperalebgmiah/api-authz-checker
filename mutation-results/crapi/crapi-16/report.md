# Access-control report: crAPI

- Target: `http://127.0.0.1:8888`
- Policy: ``
- Run at (UTC): crapi-16
- Test cases: 80; allowed: 18; enforced: 37; over-restricted: 2; violation: 23

## Findings

### 1. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user2`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/e4836137-5327-4c03-9c6b-44ae638c3bd3/location` returned HTTP 200
- Confirmed by: response contains 'cc635ed546@example.com': True
- Response excerpt: `{"carId":"e4836137-5327-4c03-9c6b-44ae638c3bd3","vehicleLocation":{"id":5,"latitude":"37.406769","longitude":"-94.705528"},"fullName":"cc635ed546","email":"cc63`

### 2. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/e4836137-5327-4c03-9c6b-44ae638c3bd3/location` returned HTTP 200
- Confirmed by: response contains 'cc635ed546@example.com': True
- Response excerpt: `{"carId":"e4836137-5327-4c03-9c6b-44ae638c3bd3","vehicleLocation":{"id":5,"latitude":"37.406769","longitude":"-94.705528"},"fullName":"cc635ed546","email":"cc63`

### 3. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user1`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/d91591e4-4739-4dcc-9e45-a7786e9ab6e9/location` returned HTTP 200
- Confirmed by: response contains 'cc4390b908@example.com': True
- Response excerpt: `{"carId":"d91591e4-4739-4dcc-9e45-a7786e9ab6e9","vehicleLocation":{"id":5,"latitude":"37.406769","longitude":"-94.705528"},"fullName":"cc4390b908","email":"cc43`

### 4. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/d91591e4-4739-4dcc-9e45-a7786e9ab6e9/location` returned HTTP 200
- Confirmed by: response contains 'cc4390b908@example.com': True
- Response excerpt: `{"carId":"d91591e4-4739-4dcc-9e45-a7786e9ab6e9","vehicleLocation":{"id":5,"latitude":"37.406769","longitude":"-94.705528"},"fullName":"cc4390b908","email":"cc43`

### 5. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=209` returned HTTP 200
- Confirmed by: response contains 'cc-67982083fa23': True
- Response excerpt: `{"id":209,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":610,"vin":"0KE521Z3VT08A0262","owner":{`

### 6. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=210` returned HTTP 200
- Confirmed by: response contains 'cc-0ee1ff4b4c72': True
- Response excerpt: `{"id":210,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":610,"vin":"0KE521Z3VT08A0262","owner":{`

### 7. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=212` returned HTTP 200
- Confirmed by: response contains 'cc-61746c86f610': True
- Response excerpt: `{"id":212,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":611,"vin":"H9VZ58642W1869VH5","owner":{`

### 8. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=214` returned HTTP 200
- Confirmed by: response contains 'cc-b0f224d5db1c': True
- Response excerpt: `{"id":214,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":611,"vin":"H9VZ58642W1869VH5","owner":{`

### 9. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/560` returned HTTP 200
- Confirmed by: response contains 'cc8e1ef172@example.com': True
- Response excerpt: `{"order":{"id":560,"user":{"email":"cc8e1ef172@example.com","number":"7828059432"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 10. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/561` returned HTTP 200
- Confirmed by: response contains 'cc8e1ef172@example.com': True
- Response excerpt: `{"order":{"id":561,"user":{"email":"cc8e1ef172@example.com","number":"7828059432"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 11. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/562` returned HTTP 200
- Confirmed by: response contains 'cc8e1ef172@example.com': True
- Response excerpt: `{"order":{"id":562,"user":{"email":"cc8e1ef172@example.com","number":"7828059432"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 12. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/563` returned HTTP 200
- Confirmed by: response contains 'cca1bb9194@example.com': True
- Response excerpt: `{"order":{"id":563,"user":{"email":"cca1bb9194@example.com","number":"7186262298"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 13. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/565` returned HTTP 200
- Confirmed by: response contains 'cca1bb9194@example.com': True
- Response excerpt: `{"order":{"id":565,"user":{"email":"cca1bb9194@example.com","number":"7186262298"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 14. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/566` returned HTTP 200
- Confirmed by: response contains 'cca1bb9194@example.com': True
- Response excerpt: `{"order":{"id":566,"user":{"email":"cca1bb9194@example.com","number":"7186262298"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 15. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user1`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/298` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-2c15085dc1ae': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 16. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user2`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/299` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-87729745a5be': True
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

### 19. BFLA: workshop-users-admin-only

- Policy: Only administrators may list every user of the workshop with their credit.
- Caller: `anonymous`
- Request: `GET /workshop/api/management/users/all` returned HTTP 200
- Confirmed by: response contains 'available_credit': True
- Response excerpt: `{"users":[{"user":{"email":"adam007@example.com","number":"9876895423"},"available_credit":100.0},{"user":{"email":"pogba006@example.com","number":"9876570006"}`

### 20. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user1`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-200e69266f9d"': True
- Response excerpt: `{"id":75,"name":"cc-200e69266f9d","price":"1.00","image_url":"images/seat.svg"}`

### 21. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user2`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-950481c619b2"': True
- Response excerpt: `{"id":76,"name":"cc-950481c619b2","price":"1.00","image_url":"images/seat.svg"}`

### 22. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user1`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'ccf8644174080a' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

### 23. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user2`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'ccfa13ef987165' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| vehicle-location-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc635ed546@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc635ed546@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc635ed546@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc635ed546@example.com': False |
| vehicle-location-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc4390b908@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc4390b908@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc4390b908@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc4390b908@example.com': False |
| service-report-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-d731afb7ff66': True |
| service-report-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc-67982083fa23': True |
| service-report-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc-0ee1ff4b4c72': True |
| service-report-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-ea4d1491eae7': False |
| service-report-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc-61746c86f610': True |
| service-report-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-fe7f5e4ee613': True |
| service-report-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc-b0f224d5db1c': True |
| service-report-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-565920f47d23': False |
| video-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-1991959e0379': True |
| video-read-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | response contains 'cc-01c5c0b9a7f6': False |
| video-read-owner-only | BOLA | admin | user1 | deny | enforced | 404 | response contains 'cc-b9fac20235cc': False |
| video-read-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-0cae0d810a52': False |
| video-read-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | response contains 'cc-e37bd212e282': False |
| video-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-21cf65b82044': True |
| video-read-owner-only | BOLA | admin | user2 | deny | enforced | 404 | response contains 'cc-4402547cd571': False |
| video-read-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-86efbe000c5b': False |
| video-rename-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows 'cc-b8e54d556b96' stored on 294: True |
| video-rename-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up shows 'cc-36f11ceb5671' stored on 294: False |
| video-rename-owner-only | BOLA | admin | user1 | deny | enforced | 200 | follow-up shows 'cc-a351e2c3a2a5' stored on 294: False |
| video-rename-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows 'cc-cc46a9f55d46' stored on 294: False |
| video-rename-owner-only | BOLA | user1 | user2 | deny | enforced | 200 | follow-up shows 'cc-dc75e74b4796' stored on 295: False |
| video-rename-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows 'cc-26a76f62c5c1' stored on 295: True |
| video-rename-owner-only | BOLA | admin | user2 | deny | enforced | 200 | follow-up shows 'cc-61790300a19b' stored on 295: False |
| video-rename-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows 'cc-ef4b47cea414' stored on 295: False |
| video-delete-owner-only | BOLA | user1 | user1 | allow | over-restricted | 404 | follow-up no longer shows 'cc-efbeb84a4136': False |
| video-delete-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-58d386507865': False |
| video-delete-owner-only | BOLA | admin | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-5549ff7b4bc8': False |
| video-delete-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-317b9dd237f1': False |
| video-delete-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-131f868d5104': False |
| video-delete-owner-only | BOLA | user2 | user2 | allow | over-restricted | 404 | follow-up no longer shows 'cc-16f26715fe60': False |
| video-delete-owner-only | BOLA | admin | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-514030b7612f': False |
| video-delete-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up no longer shows 'cc-9e2e79faa321': False |
| order-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc8e1ef172@example.com': True |
| order-read-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc8e1ef172@example.com': True |
| order-read-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc8e1ef172@example.com': True |
| order-read-owner-only | BOLA | anonymous | user1 | deny | violation | 200 | response contains 'cc8e1ef172@example.com': True |
| order-read-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cca1bb9194@example.com': True |
| order-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cca1bb9194@example.com': True |
| order-read-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cca1bb9194@example.com': True |
| order-read-owner-only | BOLA | anonymous | user2 | deny | violation | 200 | response contains 'cca1bb9194@example.com': True |
| order-update-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"quantity":28' stored on 567: True |
| order-update-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"quantity":44' stored on 568: False |
| order-update-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"quantity":28' stored on 569: False |
| order-update-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"quantity":75' stored on 570: False |
| order-update-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"quantity":64' stored on 571: False |
| order-update-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"quantity":76' stored on 572: True |
| order-update-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"quantity":31' stored on 573: False |
| order-update-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"quantity":98' stored on 574: False |
| order-return-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 575: True |
| order-return-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 576: False |
| order-return-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 577: False |
| order-return-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 578: False |
| order-return-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 579: False |
| order-return-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 580: True |
| order-return-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 581: False |
| order-return-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 582: False |
| admin-video-delete-admin-only | BFLA | user1 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-2c15085dc1ae': True |
| admin-video-delete-admin-only | BFLA | user2 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-87729745a5be': True |
| admin-video-delete-admin-only | BFLA | admin | user1 | allow | allowed | 200 | follow-up no longer shows 'cc-1dbf464d765a': True |
| admin-video-delete-admin-only | BFLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-70f2638d93a2': False |
| workshop-users-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | anonymous |  | deny | violation | 200 | response contains 'available_credit': True |
| product-create-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains '"name":"cc-200e69266f9d"': True |
| product-create-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains '"name":"cc-950481c619b2"': True |
| product-create-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"name":"cc-a06df5bc46f6"': True |
| product-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains '"name":"cc-a09cd6826f9c"': False |
| coupon-create-admin-only | BFLA | user1 |  | deny | violation | 200 | follow-up shows 'ccf8644174080a' stored on None: True |
| coupon-create-admin-only | BFLA | user2 |  | deny | violation | 200 | follow-up shows 'ccfa13ef987165' stored on None: True |
| coupon-create-admin-only | BFLA | admin |  | allow | allowed | 200 | follow-up shows 'cce04d90f61462' stored on None: True |
| coupon-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | follow-up shows 'cc57e3504e1c43' stored on None: False |
