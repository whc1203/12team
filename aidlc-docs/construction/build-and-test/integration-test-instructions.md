# Integration Test Instructions - Table Order Service

## Overview

Integration tests는 여러 컴포넌트 간의 상호작용을 검증합니다:
- Backend API ↔ Database
- Frontend ↔ Backend API
- Service Layer ↔ Data Access Layer
- External Services (S3, SSE)

---

## Prerequisites

### System Requirements
- Backend 서버 실행 가능 상태
- Frontend 빌드 완료
- PostgreSQL 테스트 데이터베이스
- AWS 자격 증명 (S3 테스트용)

### Environment Setup
```bash
# Set integration test environment
export ENVIRONMENT="integration"
export DATABASE_URL="postgresql://user:password@localhost/table_order_integration_db"
export JWT_SECRET="integration-test-secret"
export AWS_ACCESS_KEY_ID="your-test-access-key"
export AWS_SECRET_ACCESS_KEY="your-test-secret-key"
export AWS_S3_BUCKET="test-bucket"
```

---

## Setup Integration Test Environment

### 1. Create Integration Test Database

```bash
# Create integration test database
createdb table_order_integration_db

# Run migrations
cd backend
source venv/bin/activate
alembic upgrade head
```

### 2. Seed Test Data

```bash
# Run seed script to populate test data
python scripts/seed_test_data.py

# Verify data seeded
psql table_order_integration_db -c "SELECT COUNT(*) FROM stores;"
psql table_order_integration_db -c "SELECT COUNT(*) FROM menu_items;"
```

**Expected Test Data**:
- 1 Store
- 1 Admin user
- 5 Tables
- 3 Menu categories
- 15 Menu items

### 3. Start Backend Server

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**Verify Backend Running**:
```bash
curl http://localhost:8000/health
# Expected: {"status": "healthy"}
```

### 4. Start Frontend Development Server (Optional)

```bash
cd frontend
npm run dev
```

---

## Integration Test Scenarios

### Scenario 1: Admin Login → Menu Management

**Purpose**: 관리자 로그인 후 메뉴 생성/수정/삭제 플로우 검증

#### Test Steps

**1. Admin Login**
```bash
curl -X POST http://localhost:8000/api/admin/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

**Expected Response**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "admin": {
    "id": 1,
    "username": "admin",
    "store_id": 1
  }
}
```

**2. Create Menu Item**
```bash
TOKEN="<access_token_from_step_1>"

curl -X POST http://localhost:8000/api/admin/menu \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Integration Test Pizza",
    "description": "Test menu item",
    "price": 15000,
    "category_id": 1,
    "is_available": true
  }'
```

**Expected Response**:
```json
{
  "id": 16,
  "name": "Integration Test Pizza",
  "price": 15000,
  "category_id": 1,
  "is_available": true
}
```

**3. Update Menu Item**
```bash
curl -X PUT http://localhost:8000/api/admin/menu/16 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "price": 18000,
    "is_available": false
  }'
```

**Expected Response**:
```json
{
  "id": 16,
  "name": "Integration Test Pizza",
  "price": 18000,
  "is_available": false
}
```

**4. Delete Menu Item**
```bash
curl -X DELETE http://localhost:8000/api/admin/menu/16 \
  -H "Authorization: Bearer $TOKEN"
```

**Expected Response**: `204 No Content`

**5. Verify Database State**
```bash
psql table_order_integration_db -c "SELECT * FROM menu_items WHERE id = 16;"
# Expected: 0 rows (deleted)
```

---

### Scenario 2: Customer Order Flow (End-to-End)

**Purpose**: 고객 로그인 → 메뉴 조회 → 장바구니 → 주문 생성 → 상태 변경 플로우 검증

#### Test Steps

**1. Customer Login (Table Session)**
```bash
curl -X POST http://localhost:8000/api/customer/login \
  -H "Content-Type: application/json" \
  -d '{
    "table_number": "1",
    "store_id": 1
  }'
```

**Expected Response**:
```json
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "table_id": 1,
  "table_number": "1"
}
```

**2. Get Menu List**
```bash
SESSION_ID="<session_id_from_step_1>"

curl -X GET "http://localhost:8000/api/customer/menu?store_id=1" \
  -H "X-Session-ID: $SESSION_ID"
```

**Expected Response**:
```json
{
  "categories": [
    {
      "id": 1,
      "name": "Main Dishes",
      "items": [
        {
          "id": 1,
          "name": "Margherita Pizza",
          "price": 12000,
          "is_available": true
        }
      ]
    }
  ]
}
```

**3. Add Items to Cart**
```bash
curl -X POST http://localhost:8000/api/customer/cart \
  -H "X-Session-ID: $SESSION_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "menu_item_id": 1,
    "quantity": 2
  }'

curl -X POST http://localhost:8000/api/customer/cart \
  -H "X-Session-ID: $SESSION_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "menu_item_id": 2,
    "quantity": 1
  }'
```

**Expected Response**: `200 OK`

**4. Get Cart**
```bash
curl -X GET http://localhost:8000/api/customer/cart \
  -H "X-Session-ID: $SESSION_ID"
```

**Expected Response**:
```json
{
  "items": [
    {
      "menu_item_id": 1,
      "name": "Margherita Pizza",
      "price": 12000,
      "quantity": 2,
      "subtotal": 24000
    },
    {
      "menu_item_id": 2,
      "name": "Caesar Salad",
      "price": 8000,
      "quantity": 1,
      "subtotal": 8000
    }
  ],
  "total": 32000
}
```

**5. Create Order**
```bash
curl -X POST http://localhost:8000/api/customer/orders \
  -H "X-Session-ID: $SESSION_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {"menu_item_id": 1, "quantity": 2},
      {"menu_item_id": 2, "quantity": 1}
    ]
  }'
```

**Expected Response**:
```json
{
  "order_id": 1,
  "order_number": "20260209-001",
  "status": "pending",
  "total_amount": 32000,
  "items": [...]
}
```

**6. Admin Updates Order Status**
```bash
# Login as admin first (see Scenario 1)
TOKEN="<admin_access_token>"

curl -X PATCH http://localhost:8000/api/admin/orders/1/status \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "preparing"
  }'
```

**Expected Response**:
```json
{
  "order_id": 1,
  "status": "preparing",
  "updated_at": "2026-02-09T12:34:56Z"
}
```

**7. Verify Order History**
```bash
psql table_order_integration_db -c "SELECT * FROM order_history WHERE order_id = 1 ORDER BY changed_at;"
```

**Expected Output**:
```
 id | order_id | old_status | new_status |       changed_at        
----+----------+------------+------------+-------------------------
  1 |        1 | NULL       | pending    | 2026-02-09 12:30:00
  2 |        1 | pending    | preparing  | 2026-02-09 12:34:56
```

---

### Scenario 3: SSE (Server-Sent Events) Integration

**Purpose**: 주문 상태 변경 시 SSE를 통한 실시간 알림 검증

#### Test Steps

**1. Open SSE Connection (Customer)**
```bash
# In terminal 1: Open SSE connection
curl -N http://localhost:8000/api/customer/orders/stream?session_id=$SESSION_ID
```

**2. Update Order Status (Admin)**
```bash
# In terminal 2: Update order status
TOKEN="<admin_access_token>"

curl -X PATCH http://localhost:8000/api/admin/orders/1/status \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"status": "ready"}'
```

**3. Verify SSE Event Received**

**Expected Output in Terminal 1**:
```
data: {"event": "order_status_changed", "order_id": 1, "status": "ready", "timestamp": "2026-02-09T12:40:00Z"}
```

---

### Scenario 4: Image Upload Integration (S3)

**Purpose**: 메뉴 이미지 업로드 및 S3 저장 검증

#### Test Steps

**1. Upload Menu Image**
```bash
TOKEN="<admin_access_token>"

curl -X POST http://localhost:8000/api/admin/menu/1/image \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@test-image.jpg"
```

**Expected Response**:
```json
{
  "image_url": "https://test-bucket.s3.amazonaws.com/menu-images/1-abc123.jpg"
}
```

**2. Verify Image in S3**
```bash
aws s3 ls s3://test-bucket/menu-images/
```

**Expected Output**:
```
2026-02-09 12:45:00    123456 1-abc123.jpg
```

**3. Get Menu Item with Image**
```bash
curl -X GET http://localhost:8000/api/customer/menu/1
```

**Expected Response**:
```json
{
  "id": 1,
  "name": "Margherita Pizza",
  "image_url": "https://test-bucket.s3.amazonaws.com/menu-images/1-abc123.jpg"
}
```

---

### Scenario 5: Concurrent Order Creation

**Purpose**: 동시 주문 생성 시 데이터 일관성 검증

#### Test Steps

**1. Create Multiple Sessions**
```bash
# Session 1
SESSION_1=$(curl -s -X POST http://localhost:8000/api/customer/login \
  -H "Content-Type: application/json" \
  -d '{"table_number": "2", "store_id": 1}' | jq -r '.session_id')

# Session 2
SESSION_2=$(curl -s -X POST http://localhost:8000/api/customer/login \
  -H "Content-Type: application/json" \
  -d '{"table_number": "3", "store_id": 1}' | jq -r '.session_id')
```

**2. Create Orders Concurrently**
```bash
# Run both commands simultaneously
curl -X POST http://localhost:8000/api/customer/orders \
  -H "X-Session-ID: $SESSION_1" \
  -H "Content-Type: application/json" \
  -d '{"items": [{"menu_item_id": 1, "quantity": 1}]}' &

curl -X POST http://localhost:8000/api/customer/orders \
  -H "X-Session-ID: $SESSION_2" \
  -H "Content-Type: application/json" \
  -d '{"items": [{"menu_item_id": 1, "quantity": 1}]}' &

wait
```

**3. Verify Both Orders Created**
```bash
psql table_order_integration_db -c "SELECT id, order_number, table_id, status FROM orders ORDER BY id;"
```

**Expected Output**:
```
 id | order_number | table_id | status  
----+--------------+----------+---------
  1 | 20260209-001 |        2 | pending
  2 | 20260209-002 |        3 | pending
```

---

## Automated Integration Test Execution

### Run All Integration Tests

```bash
cd backend
pytest tests/integration -v --tb=short

# Run with detailed output
pytest tests/integration -v -s
```

**Expected Output**:
```
tests/integration/test_admin_flow.py::test_admin_login_and_menu_management PASSED
tests/integration/test_customer_flow.py::test_customer_order_flow PASSED
tests/integration/test_sse.py::test_sse_order_notifications PASSED
tests/integration/test_s3.py::test_image_upload PASSED
tests/integration/test_concurrency.py::test_concurrent_orders PASSED

========================= 5 passed in 12.34s =========================
```

---

## Cleanup

### 1. Stop Services
```bash
# Stop backend server (Ctrl+C)
# Stop frontend server (Ctrl+C)
```

### 2. Clean Test Database
```bash
# Drop integration test database
dropdb table_order_integration_db

# Or truncate tables
psql table_order_integration_db -c "TRUNCATE orders, order_items, table_sessions CASCADE;"
```

### 3. Clean S3 Test Bucket
```bash
aws s3 rm s3://test-bucket/menu-images/ --recursive
```

---

## Troubleshooting

### Integration Test Fails with Connection Refused

**Cause**: Backend 서버가 실행되지 않음

**Solution**:
```bash
# Check if backend is running
curl http://localhost:8000/health

# Start backend if not running
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### SSE Test Fails with Timeout

**Cause**: SSE 연결이 설정되지 않거나 이벤트가 전송되지 않음

**Solution**:
1. SSE endpoint 확인: `curl -N http://localhost:8000/api/customer/orders/stream?session_id=...`
2. Backend 로그 확인: SSE 이벤트 전송 로그
3. Firewall/Proxy 설정 확인

### S3 Upload Fails with Access Denied

**Cause**: AWS 자격 증명이 잘못되었거나 S3 버킷 권한 부족

**Solution**:
```bash
# Verify AWS credentials
aws sts get-caller-identity

# Check S3 bucket permissions
aws s3api get-bucket-policy --bucket test-bucket

# Test S3 upload manually
aws s3 cp test-image.jpg s3://test-bucket/test/
```

### Concurrent Test Fails with Deadlock

**Cause**: 데이터베이스 트랜잭션 충돌 또는 잠금 대기

**Solution**:
1. Database isolation level 확인: `SHOW transaction_isolation;`
2. 트랜잭션 타임아웃 설정 확인
3. 비관적 잠금 로직 검토 (Order Service)

---

## Integration Test Checklist

- [ ] Integration test database 생성 및 마이그레이션
- [ ] Test data seeding 완료
- [ ] Backend 서버 실행 중
- [ ] Admin login → Menu management 시나리오 통과
- [ ] Customer order flow 시나리오 통과
- [ ] SSE integration 시나리오 통과
- [ ] S3 image upload 시나리오 통과
- [ ] Concurrent order creation 시나리오 통과
- [ ] 모든 automated integration tests 통과

---

## Test Results Summary

### Expected Results
- **Manual Scenarios**: 5 scenarios passed
- **Automated Tests**: 5+ tests passed, 0 failures
- **Total Test Time**: 10-20 seconds

### Test Logs
- **Backend Logs**: Console output from uvicorn
- **Database Logs**: PostgreSQL logs
- **S3 Logs**: AWS CloudTrail (if enabled)

---

## Next Steps

After successful integration test execution:
1. Review test results and logs
2. Address any failing scenarios
3. Proceed to performance tests (see `performance-test-instructions.md`)
4. Update `build-and-test-summary.md` with results
