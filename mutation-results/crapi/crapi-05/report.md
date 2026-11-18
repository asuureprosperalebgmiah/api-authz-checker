# Access-control report: crAPI

- Target: `http://127.0.0.1:8888`
- Policy: ``
- Run at (UTC): crapi-05
- Test cases: 80; allowed: 18; enforced: 38; over-restricted: 2; violation: 22

## Findings

### 1. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user2`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/b1007a77-9387-4c05-9740-0e8498c3f902/location` returned HTTP 200
- Confirmed by: response contains 'ccd538b65a@example.com': True
- Response excerpt: `{"carId":"b1007a77-9387-4c05-9740-0e8498c3f902","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"ccd538b65a","email":"ccd5`

### 2. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/b1007a77-9387-4c05-9740-0e8498c3f902/location` returned HTTP 200
- Confirmed by: response contains 'ccd538b65a@example.com': True
- Response excerpt: `{"carId":"b1007a77-9387-4c05-9740-0e8498c3f902","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"ccd538b65a","email":"ccd5`

### 3. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user1`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/f2dcf7f9-f7ca-4a8a-8a43-64a76694a98e/location` returned HTTP 200
- Confirmed by: response contains 'cc77a0f897@example.com': True
- Response excerpt: `{"carId":"f2dcf7f9-f7ca-4a8a-8a43-64a76694a98e","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"cc77a0f897","email":"cc77`

### 4. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/f2dcf7f9-f7ca-4a8a-8a43-64a76694a98e/location` returned HTTP 200
- Confirmed by: response contains 'cc77a0f897@example.com': True
- Response excerpt: `{"carId":"f2dcf7f9-f7ca-4a8a-8a43-64a76694a98e","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"cc77a0f897","email":"cc77`

### 5. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=113` returned HTTP 200
- Confirmed by: response contains 'cc-7b00fb4b4b40': True
- Response excerpt: `{"id":113,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":322,"vin":"91TWEA1CT24FA0M7Y","owner":{`

### 6. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=114` returned HTTP 200
- Confirmed by: response contains 'cc-8338a7c1b398': True
- Response excerpt: `{"id":114,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":322,"vin":"91TWEA1CT24FA0M7Y","owner":{`

### 7. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=116` returned HTTP 200
- Confirmed by: response contains 'cc-be0bf914e246': True
- Response excerpt: `{"id":116,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":323,"vin":"1U5Y8MN76W63535GM","owner":{`

### 8. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=118` returned HTTP 200
- Confirmed by: response contains 'cc-d3b27c66fd66': True
- Response excerpt: `{"id":118,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":323,"vin":"1U5Y8MN76W63535GM","owner":{`

### 9. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/320` returned HTTP 200
- Confirmed by: response contains 'cc0b568100@example.com': True
- Response excerpt: `{"order":{"id":320,"user":{"email":"cc0b568100@example.com","number":"7945386285"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 10. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/321` returned HTTP 200
- Confirmed by: response contains 'cc0b568100@example.com': True
- Response excerpt: `{"order":{"id":321,"user":{"email":"cc0b568100@example.com","number":"7945386285"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 11. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/322` returned HTTP 200
- Confirmed by: response contains 'cc0b568100@example.com': True
- Response excerpt: `{"order":{"id":322,"user":{"email":"cc0b568100@example.com","number":"7945386285"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 12. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/323` returned HTTP 200
- Confirmed by: response contains 'ccd325a746@example.com': True
- Response excerpt: `{"order":{"id":323,"user":{"email":"ccd325a746@example.com","number":"7065729686"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 13. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/325` returned HTTP 200
- Confirmed by: response contains 'ccd325a746@example.com': True
- Response excerpt: `{"order":{"id":325,"user":{"email":"ccd325a746@example.com","number":"7065729686"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 14. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/326` returned HTTP 200
- Confirmed by: response contains 'ccd325a746@example.com': True
- Response excerpt: `{"order":{"id":326,"user":{"email":"ccd325a746@example.com","number":"7065729686"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 15. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user1`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/178` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-fca0727cc1ed': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 16. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user2`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/179` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-6a5070d9543d': True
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
- Confirmed by: response contains '"name":"cc-8301ba6ec3cb"': True
- Response excerpt: `{"id":42,"name":"cc-8301ba6ec3cb","price":"1.00","image_url":"images/seat.svg"}`

### 20. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user2`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-5eee7f7aea4a"': True
- Response excerpt: `{"id":43,"name":"cc-5eee7f7aea4a","price":"1.00","image_url":"images/seat.svg"}`

### 21. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user1`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc2971dcca586b' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

### 22. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user2`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc7f6479abc5fd' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| vehicle-location-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'ccd538b65a@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'ccd538b65a@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'ccd538b65a@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'ccd538b65a@example.com': False |
| vehicle-location-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc77a0f897@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc77a0f897@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc77a0f897@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc77a0f897@example.com': False |
| service-report-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-6aecaef70baf': True |
| service-report-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc-7b00fb4b4b40': True |
| service-report-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc-8338a7c1b398': True |
| service-report-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-5945ae51fb82': False |
| service-report-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc-be0bf914e246': True |
| service-report-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-b81aaf6d3fe0': True |
| service-report-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc-d3b27c66fd66': True |
| service-report-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-23b438cdf4d3': False |
| video-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-78a05c973e88': True |
| video-read-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | response contains 'cc-3bb4e85a959d': False |
| video-read-owner-only | BOLA | admin | user1 | deny | enforced | 404 | response contains 'cc-1459cc05cc2a': False |
| video-read-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-9af9bcbec15b': False |
| video-read-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | response contains 'cc-3a150af929eb': False |
| video-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-a827c6136068': True |
| video-read-owner-only | BOLA | admin | user2 | deny | enforced | 404 | response contains 'cc-5eb008339697': False |
| video-read-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-6a8f511628b2': False |
| video-rename-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows 'cc-5117ec9f0567' stored on 174: True |
| video-rename-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up shows 'cc-274bcba5623f' stored on 174: False |
| video-rename-owner-only | BOLA | admin | user1 | deny | enforced | 200 | follow-up shows 'cc-b1053cf9b3ed' stored on 174: False |
| video-rename-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows 'cc-6fce86eb45be' stored on 174: False |
| video-rename-owner-only | BOLA | user1 | user2 | deny | enforced | 200 | follow-up shows 'cc-2253eaeb57d7' stored on 175: False |
| video-rename-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows 'cc-d9e40abd394b' stored on 175: True |
| video-rename-owner-only | BOLA | admin | user2 | deny | enforced | 200 | follow-up shows 'cc-60f7b347742c' stored on 175: False |
| video-rename-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows 'cc-f011a100a857' stored on 175: False |
| video-delete-owner-only | BOLA | user1 | user1 | allow | over-restricted | 404 | follow-up no longer shows 'cc-8187d7ae98b0': False |
| video-delete-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-23ed4b941c2a': False |
| video-delete-owner-only | BOLA | admin | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-8195d3a92af7': False |
| video-delete-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-203c7f274bd7': False |
| video-delete-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-b2e4d7a4316f': False |
| video-delete-owner-only | BOLA | user2 | user2 | allow | over-restricted | 404 | follow-up no longer shows 'cc-86e48a1ec7b8': False |
| video-delete-owner-only | BOLA | admin | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-9438df215d7b': False |
| video-delete-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up no longer shows 'cc-92d2f6c5a34e': False |
| order-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc0b568100@example.com': True |
| order-read-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc0b568100@example.com': True |
| order-read-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc0b568100@example.com': True |
| order-read-owner-only | BOLA | anonymous | user1 | deny | violation | 200 | response contains 'cc0b568100@example.com': True |
| order-read-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'ccd325a746@example.com': True |
| order-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'ccd325a746@example.com': True |
| order-read-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'ccd325a746@example.com': True |
| order-read-owner-only | BOLA | anonymous | user2 | deny | violation | 200 | response contains 'ccd325a746@example.com': True |
| order-update-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"quantity":79' stored on 327: True |
| order-update-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"quantity":95' stored on 328: False |
| order-update-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"quantity":24' stored on 329: False |
| order-update-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"quantity":11' stored on 330: False |
| order-update-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"quantity":78' stored on 331: False |
| order-update-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"quantity":15' stored on 332: True |
| order-update-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"quantity":93' stored on 333: False |
| order-update-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"quantity":96' stored on 334: False |
| order-return-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 335: True |
| order-return-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 336: False |
| order-return-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 337: False |
| order-return-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 338: False |
| order-return-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 339: False |
| order-return-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 340: True |
| order-return-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 341: False |
| order-return-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 342: False |
| admin-video-delete-admin-only | BFLA | user1 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-fca0727cc1ed': True |
| admin-video-delete-admin-only | BFLA | user2 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-6a5070d9543d': True |
| admin-video-delete-admin-only | BFLA | admin | user1 | allow | allowed | 200 | follow-up no longer shows 'cc-5cf326867c27': True |
| admin-video-delete-admin-only | BFLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-0a431e48821c': False |
| workshop-users-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains 'available_credit': False |
| product-create-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains '"name":"cc-8301ba6ec3cb"': True |
| product-create-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains '"name":"cc-5eee7f7aea4a"': True |
| product-create-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"name":"cc-d48ce9007478"': True |
| product-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains '"name":"cc-ae98c9f14cbe"': False |
| coupon-create-admin-only | BFLA | user1 |  | deny | violation | 200 | follow-up shows 'cc2971dcca586b' stored on None: True |
| coupon-create-admin-only | BFLA | user2 |  | deny | violation | 200 | follow-up shows 'cc7f6479abc5fd' stored on None: True |
| coupon-create-admin-only | BFLA | admin |  | allow | allowed | 200 | follow-up shows 'cc92853c59ade4' stored on None: True |
| coupon-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | follow-up shows 'cc8d9c3e11f384' stored on None: False |
