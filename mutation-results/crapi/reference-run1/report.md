# Access-control report: crAPI

- Target: `http://127.0.0.1:8888`
- Policy: ``
- Run at (UTC): reference 1
- Test cases: 80; allowed: 18; enforced: 38; over-restricted: 2; violation: 22

## Findings

### 1. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user2`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/a963f3d0-a9b4-4594-a44d-6dda19b9311e/location` returned HTTP 200
- Confirmed by: response contains 'ccc776e209@example.com': True
- Response excerpt: `{"carId":"a963f3d0-a9b4-4594-a44d-6dda19b9311e","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"ccc776e209","email":"ccc7`

### 2. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user1`
- Request: `GET /identity/api/v2/vehicle/a963f3d0-a9b4-4594-a44d-6dda19b9311e/location` returned HTTP 200
- Confirmed by: response contains 'ccc776e209@example.com': True
- Response excerpt: `{"carId":"a963f3d0-a9b4-4594-a44d-6dda19b9311e","vehicleLocation":{"id":4,"latitude":"38.206348","longitude":"-84.270172"},"fullName":"ccc776e209","email":"ccc7`

### 3. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `user1`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/b91b51bf-355a-4925-8109-1b83723b2e9d/location` returned HTTP 200
- Confirmed by: response contains 'cc823e835b@example.com': True
- Response excerpt: `{"carId":"b91b51bf-355a-4925-8109-1b83723b2e9d","vehicleLocation":{"id":1,"latitude":"32.778889","longitude":"-91.919243"},"fullName":"cc823e835b","email":"cc82`

### 4. BOLA: vehicle-location-owner-only

- Policy: A user may see the location of a vehicle only if it is their own.
- Caller: `admin`; object owner: `user2`
- Request: `GET /identity/api/v2/vehicle/b91b51bf-355a-4925-8109-1b83723b2e9d/location` returned HTTP 200
- Confirmed by: response contains 'cc823e835b@example.com': True
- Response excerpt: `{"carId":"b91b51bf-355a-4925-8109-1b83723b2e9d","vehicleLocation":{"id":1,"latitude":"32.778889","longitude":"-91.919243"},"fullName":"cc823e835b","email":"cc82`

### 5. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=57` returned HTTP 200
- Confirmed by: response contains 'cc-7d1e3865a516': True
- Response excerpt: `{"id":57,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":154,"vin":"1RVZ2FJE032ERSR48","owner":{"`

### 6. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=58` returned HTTP 200
- Confirmed by: response contains 'cc-3f51686e354a': True
- Response excerpt: `{"id":58,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":154,"vin":"1RVZ2FJE032ERSR48","owner":{"`

### 7. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=60` returned HTTP 200
- Confirmed by: response contains 'cc-a5bab5d07cc1': True
- Response excerpt: `{"id":60,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":155,"vin":"7PSPT359M21X572ZT","owner":{"`

### 8. BOLA: service-report-owner-only

- Policy: A user may read a mechanic service report only if it is for their own vehicle.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/mechanic/mechanic_report?report_id=62` returned HTTP 200
- Confirmed by: response contains 'cc-0131148181fb': True
- Response excerpt: `{"id":62,"mechanic":{"id":1,"mechanic_code":"TRAC_JHN","user":{"email":"jhon@example.com","number":""}},"vehicle":{"id":155,"vin":"7PSPT359M21X572ZT","owner":{"`

### 9. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user2`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/152` returned HTTP 200
- Confirmed by: response contains 'cca5b214fb@example.com': True
- Response excerpt: `{"order":{"id":152,"user":{"email":"cca5b214fb@example.com","number":"7533892123"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 10. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/153` returned HTTP 200
- Confirmed by: response contains 'cca5b214fb@example.com': True
- Response excerpt: `{"order":{"id":153,"user":{"email":"cca5b214fb@example.com","number":"7533892123"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 11. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user1`
- Request: `GET /workshop/api/shop/orders/154` returned HTTP 200
- Confirmed by: response contains 'cca5b214fb@example.com': True
- Response excerpt: `{"order":{"id":154,"user":{"email":"cca5b214fb@example.com","number":"7533892123"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 12. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `user1`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/155` returned HTTP 200
- Confirmed by: response contains 'cc3db21a8a@example.com': True
- Response excerpt: `{"order":{"id":155,"user":{"email":"cc3db21a8a@example.com","number":"7606399081"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 13. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `admin`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/157` returned HTTP 200
- Confirmed by: response contains 'cc3db21a8a@example.com': True
- Response excerpt: `{"order":{"id":157,"user":{"email":"cc3db21a8a@example.com","number":"7606399081"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 14. BOLA: order-read-owner-only

- Policy: A user may read an order only if they placed it.
- Caller: `anonymous`; object owner: `user2`
- Request: `GET /workshop/api/shop/orders/158` returned HTTP 200
- Confirmed by: response contains 'cc3db21a8a@example.com': True
- Response excerpt: `{"order":{"id":158,"user":{"email":"cc3db21a8a@example.com","number":"7606399081"},"product":{"id":1,"name":"Seat","price":"10.00","image_url":"images/seat.svg"`

### 15. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user1`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/108` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-c6ebb262441b': True
- Response excerpt: `{"message":"User video deleted successfully.","status":200}`

### 16. BFLA: admin-video-delete-admin-only

- Policy: Only administrators may delete another user's profile video through the admin function.
- Caller: `user2`; object owner: `user1`
- Request: `DELETE /identity/api/v2/admin/videos/109` returned HTTP 200
- Confirmed by: follow-up no longer shows 'cc-96d227effe19': True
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
- Confirmed by: response contains '"name":"cc-5f8058c599e0"': True
- Response excerpt: `{"id":21,"name":"cc-5f8058c599e0","price":"1.00","image_url":"images/seat.svg"}`

### 20. BFLA: product-create-admin-only

- Policy: Only administrators may add products to the shop catalogue.
- Caller: `user2`
- Request: `POST /workshop/api/shop/products` returned HTTP 200
- Confirmed by: response contains '"name":"cc-22d3e1bd6128"': True
- Response excerpt: `{"id":22,"name":"cc-22d3e1bd6128","price":"1.00","image_url":"images/seat.svg"}`

### 21. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user1`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc2f93ce9330f7' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

### 22. BFLA: coupon-create-admin-only

- Policy: Only administrators may create discount coupons.
- Caller: `user2`
- Request: `POST /community/api/v2/coupon/new-coupon` returned HTTP 200
- Confirmed by: follow-up shows 'cc9e32f31902d2' stored on None: True
- Response excerpt: `"Coupon Added in database"
`

## All test cases

| Rule | Category | Caller | Owner | Expected | Verdict | HTTP | Oracle |
|---|---|---|---|---|---|---|---|
| vehicle-location-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'ccc776e209@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'ccc776e209@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'ccc776e209@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'ccc776e209@example.com': False |
| vehicle-location-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc823e835b@example.com': True |
| vehicle-location-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc823e835b@example.com': True |
| vehicle-location-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc823e835b@example.com': True |
| vehicle-location-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc823e835b@example.com': False |
| service-report-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-daff31df0499': True |
| service-report-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cc-7d1e3865a516': True |
| service-report-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cc-3f51686e354a': True |
| service-report-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-d7be827cd4b1': False |
| service-report-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc-a5bab5d07cc1': True |
| service-report-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-d643b2610524': True |
| service-report-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc-0131148181fb': True |
| service-report-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-73930e8e16af': False |
| video-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cc-f86563e56177': True |
| video-read-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | response contains 'cc-33a301f84119': False |
| video-read-owner-only | BOLA | admin | user1 | deny | enforced | 404 | response contains 'cc-7d429e5831f9': False |
| video-read-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | response contains 'cc-61558d6a0002': False |
| video-read-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | response contains 'cc-85d4520d8583': False |
| video-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc-8a9137fe0ef5': True |
| video-read-owner-only | BOLA | admin | user2 | deny | enforced | 404 | response contains 'cc-b06f23db6935': False |
| video-read-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | response contains 'cc-8c67e3085c9d': False |
| video-rename-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows 'cc-50c480ba1264' stored on 104: True |
| video-rename-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up shows 'cc-8d1ae5256aab' stored on 104: False |
| video-rename-owner-only | BOLA | admin | user1 | deny | enforced | 200 | follow-up shows 'cc-de85e6d5b712' stored on 104: False |
| video-rename-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows 'cc-01f9c591e0f8' stored on 104: False |
| video-rename-owner-only | BOLA | user1 | user2 | deny | enforced | 200 | follow-up shows 'cc-6b9802e3a943' stored on 105: False |
| video-rename-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows 'cc-954d03b7bcfd' stored on 105: True |
| video-rename-owner-only | BOLA | admin | user2 | deny | enforced | 200 | follow-up shows 'cc-ca82e272afc4' stored on 105: False |
| video-rename-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows 'cc-932311dfb788' stored on 105: False |
| video-delete-owner-only | BOLA | user1 | user1 | allow | over-restricted | 404 | follow-up no longer shows 'cc-bd97a6f0a023': False |
| video-delete-owner-only | BOLA | user2 | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-d81178c93944': False |
| video-delete-owner-only | BOLA | admin | user1 | deny | enforced | 404 | follow-up no longer shows 'cc-9e9a2fe20b07': False |
| video-delete-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-85926371e923': False |
| video-delete-owner-only | BOLA | user1 | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-7158dc7e5b63': False |
| video-delete-owner-only | BOLA | user2 | user2 | allow | over-restricted | 404 | follow-up no longer shows 'cc-f4f35b9df106': False |
| video-delete-owner-only | BOLA | admin | user2 | deny | enforced | 404 | follow-up no longer shows 'cc-95a87ceff90c': False |
| video-delete-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up no longer shows 'cc-7742523eef80': False |
| order-read-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | response contains 'cca5b214fb@example.com': True |
| order-read-owner-only | BOLA | user2 | user1 | deny | violation | 200 | response contains 'cca5b214fb@example.com': True |
| order-read-owner-only | BOLA | admin | user1 | deny | violation | 200 | response contains 'cca5b214fb@example.com': True |
| order-read-owner-only | BOLA | anonymous | user1 | deny | violation | 200 | response contains 'cca5b214fb@example.com': True |
| order-read-owner-only | BOLA | user1 | user2 | deny | violation | 200 | response contains 'cc3db21a8a@example.com': True |
| order-read-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | response contains 'cc3db21a8a@example.com': True |
| order-read-owner-only | BOLA | admin | user2 | deny | violation | 200 | response contains 'cc3db21a8a@example.com': True |
| order-read-owner-only | BOLA | anonymous | user2 | deny | violation | 200 | response contains 'cc3db21a8a@example.com': True |
| order-update-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"quantity":60' stored on 159: True |
| order-update-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"quantity":93' stored on 160: False |
| order-update-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"quantity":65' stored on 161: False |
| order-update-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"quantity":23' stored on 162: False |
| order-update-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"quantity":87' stored on 163: False |
| order-update-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"quantity":85' stored on 164: True |
| order-update-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"quantity":57' stored on 165: False |
| order-update-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"quantity":24' stored on 166: False |
| order-return-owner-only | BOLA | user1 | user1 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 167: True |
| order-return-owner-only | BOLA | user2 | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 168: False |
| order-return-owner-only | BOLA | admin | user1 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 169: False |
| order-return-owner-only | BOLA | anonymous | user1 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 170: False |
| order-return-owner-only | BOLA | user1 | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 171: False |
| order-return-owner-only | BOLA | user2 | user2 | allow | allowed | 200 | follow-up shows '"status":"return pending"' stored on 172: True |
| order-return-owner-only | BOLA | admin | user2 | deny | enforced | 403 | follow-up shows '"status":"return pending"' stored on 173: False |
| order-return-owner-only | BOLA | anonymous | user2 | deny | enforced | 401 | follow-up shows '"status":"return pending"' stored on 174: False |
| admin-video-delete-admin-only | BFLA | user1 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-c6ebb262441b': True |
| admin-video-delete-admin-only | BFLA | user2 | user1 | deny | violation | 200 | follow-up no longer shows 'cc-96d227effe19': True |
| admin-video-delete-admin-only | BFLA | admin | user1 | allow | allowed | 200 | follow-up no longer shows 'cc-5ada472d97f9': True |
| admin-video-delete-admin-only | BFLA | anonymous | user1 | deny | enforced | 401 | follow-up no longer shows 'cc-b35b9b0cea79': False |
| workshop-users-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains 'available_credit': True |
| workshop-users-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains 'available_credit': False |
| product-create-admin-only | BFLA | user1 |  | deny | violation | 200 | response contains '"name":"cc-5f8058c599e0"': True |
| product-create-admin-only | BFLA | user2 |  | deny | violation | 200 | response contains '"name":"cc-22d3e1bd6128"': True |
| product-create-admin-only | BFLA | admin |  | allow | allowed | 200 | response contains '"name":"cc-304b69f3a3df"': True |
| product-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | response contains '"name":"cc-2347178944c6"': False |
| coupon-create-admin-only | BFLA | user1 |  | deny | violation | 200 | follow-up shows 'cc2f93ce9330f7' stored on None: True |
| coupon-create-admin-only | BFLA | user2 |  | deny | violation | 200 | follow-up shows 'cc9e32f31902d2' stored on None: True |
| coupon-create-admin-only | BFLA | admin |  | allow | allowed | 200 | follow-up shows 'cc69ff19a9583b' stored on None: True |
| coupon-create-admin-only | BFLA | anonymous |  | deny | enforced | 401 | follow-up shows 'cc34e74a38b364' stored on None: False |
