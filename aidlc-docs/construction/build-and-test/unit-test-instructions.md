# Unit Test Execution - Table Order Service

## Overview

**Test Approach**: Standard code generation (TDD 미사용)
- Unit tests는 코드 생성 시 함께 생성됨
- 전체 unit test suite 실행 필요

---

## Prerequisites

### Backend Tests
- Python 3.11+ 설치
- Virtual environment 활성화
- 모든 의존성 설치 완료 (`requirements.txt`)
- PostgreSQL 테스트 데이터베이스 준비

### Frontend Tests
- Node.js 18+ 설치
- 모든 의존성 설치 완료 (`npm install`)

---

## Backend Unit Tests

### 1. Setup Test Environment

```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate

# Create test database
createdb table_order_test_db

# Set test environment variables
export DATABASE_URL="postgresql://user:password@localhost/table_order_test_db"
export JWT_SECRET="test-secret-key"
export ENVIRONMENT="test"
```

### 2. Execute All Backend Unit Tests

```bash
# Run all unit tests with coverage
pytest tests/unit -v --cov=app --cov-report=html --cov-report=term

# Run specific test modules
pytest tests/unit/test_models/ -v
pytest tests/unit/test_services/ -v
pytest tests/unit/test_api/ -v
```

**Expected Output**:
```
======================== test session starts =========================
platform linux -- Python 3.11.0, pytest-7.4.0, pluggy-1.2.0
collected 45 items

tests/unit/test_models/test_menu.py ........                   [ 17%]
tests/unit/test_models/test_order.py .......                   [ 33%]
tests/unit/test_models/test_table.py ......                    [ 46%]
tests/unit/test_services/test_auth.py .......                  [ 62%]
tests/unit/test_services/test_menu.py ........                 [ 80%]
tests/unit/test_services/test_order.py .........               [100%]

========================= 45 passed in 5.23s =========================

---------- coverage: platform linux, python 3.11.0 -----------
Name                              Stmts   Miss  Cover
-----------------------------------------------------
app/models/menu.py                   45      3    93%
app/models/order.py                  52      4    92%
app/models/table.py                  38      2    95%
app/services/auth.py                 67      5    93%
app/services/menu.py                 78      6    92%
app/services/order.py                95      7    93%
-----------------------------------------------------
TOTAL                               375     27    93%
```

### 3. Review Test Coverage

```bash
# Open HTML coverage report
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
start htmlcov/index.html  # Windows
```

**Coverage Targets**:
- **Overall Coverage**: 70-90% (Target: 85%+)
- **Critical Services**: 90%+ (Auth, Order, Payment)
- **Models**: 85%+
- **API Endpoints**: 80%+

---

## Frontend Unit Tests

### 1. Execute All Frontend Unit Tests

```bash
cd frontend

# Run all unit tests
npm test

# Run with coverage
npm test -- --coverage

# Run in watch mode (development)
npm test -- --watch
```

**Expected Output**:
```
PASS  src/components/MenuList.test.jsx
PASS  src/components/OrderSummary.test.jsx
PASS  src/pages/customer/MenuPage.test.jsx
PASS  src/pages/admin/OrderManagement.test.jsx
PASS  src/services/api.test.js
PASS  src/utils/validation.test.js

Test Suites: 6 passed, 6 total
Tests:       42 passed, 42 total
Snapshots:   0 total
Time:        3.456 s
Ran all test suites.

----------------------|---------|----------|---------|---------|
File                  | % Stmts | % Branch | % Funcs | % Lines |
----------------------|---------|----------|---------|---------|
All files             |   87.23 |    82.45 |   89.12 |   87.56 |
 components/          |   92.34 |    88.67 |   94.23 |   92.45 |
 pages/               |   85.67 |    79.34 |   87.89 |   85.78 |
 services/            |   89.45 |    84.56 |   91.23 |   89.67 |
 utils/               |   78.90 |    72.34 |   80.45 |   79.12 |
----------------------|---------|----------|---------|---------|
```

### 2. Review Test Results

**Coverage Targets**:
- **Overall Coverage**: 70-90% (Target: 85%+)
- **Components**: 85%+
- **Services**: 90%+
- **Utils**: 75%+

---

## Test Categories

### Backend Unit Tests

#### 1. Model Tests (`tests/unit/test_models/`)
- **Entity validation**: 필드 제약 조건, 데이터 타입
- **Relationships**: Foreign key, cascade 동작
- **Business logic**: 엔티티 메서드, 계산 로직

**Example Test Cases**:
- `test_menu_item_creation`: MenuItem 생성 및 필드 검증
- `test_order_total_calculation`: Order 총액 계산 로직
- `test_table_session_validation`: TableSession 유효성 검증

#### 2. Service Tests (`tests/unit/test_services/`)
- **Business logic**: 서비스 메서드 동작
- **Error handling**: 예외 처리, 에러 응답
- **Data transformation**: DTO 변환, 데이터 매핑

**Example Test Cases**:
- `test_create_order_success`: 주문 생성 성공 케이스
- `test_create_order_invalid_menu`: 잘못된 메뉴 ID로 주문 실패
- `test_update_order_status`: 주문 상태 변경 로직

#### 3. API Tests (`tests/unit/test_api/`)
- **Request validation**: 입력 검증, 스키마 검증
- **Response format**: 응답 구조, 상태 코드
- **Authentication**: 인증 토큰 검증

**Example Test Cases**:
- `test_login_success`: 로그인 성공 및 토큰 발급
- `test_get_menu_list`: 메뉴 목록 조회 API
- `test_create_order_unauthorized`: 인증 없이 주문 생성 실패

### Frontend Unit Tests

#### 1. Component Tests (`src/components/*.test.jsx`)
- **Rendering**: 컴포넌트 렌더링 검증
- **User interaction**: 클릭, 입력 이벤트 처리
- **Props validation**: Props 전달 및 동작

**Example Test Cases**:
- `test_menu_list_renders`: MenuList 컴포넌트 렌더링
- `test_add_to_cart_button`: 장바구니 추가 버튼 클릭
- `test_order_summary_display`: 주문 요약 표시

#### 2. Service Tests (`src/services/*.test.js`)
- **API calls**: API 호출 및 응답 처리
- **Error handling**: 네트워크 에러, API 에러 처리
- **Data transformation**: 응답 데이터 변환

**Example Test Cases**:
- `test_fetch_menu_items`: 메뉴 아이템 조회 API 호출
- `test_create_order_api`: 주문 생성 API 호출
- `test_api_error_handling`: API 에러 처리

#### 3. Utility Tests (`src/utils/*.test.js`)
- **Validation**: 입력 검증 함수
- **Formatting**: 데이터 포맷팅 함수
- **Helper functions**: 유틸리티 함수

**Example Test Cases**:
- `test_validate_table_number`: 테이블 번호 검증
- `test_format_price`: 가격 포맷팅
- `test_calculate_total`: 총액 계산

---

## Troubleshooting

### Backend Tests Fail with Database Connection Error

**Cause**: 테스트 데이터베이스가 생성되지 않았거나 연결 실패

**Solution**:
```bash
# Create test database
createdb table_order_test_db

# Check DATABASE_URL environment variable
echo $DATABASE_URL

# Verify PostgreSQL is running
sudo systemctl status postgresql
```

### Backend Tests Fail with Import Errors

**Cause**: 의존성이 설치되지 않았거나 virtual environment 미활성화

**Solution**:
```bash
# Activate virtual environment
source venv/bin/activate  # Windows: venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt

# Verify pytest is installed
pytest --version
```

### Frontend Tests Fail with Module Not Found

**Cause**: node_modules가 설치되지 않았거나 손상됨

**Solution**:
```bash
# Remove and reinstall dependencies
rm -rf node_modules package-lock.json
npm install

# Verify test framework is installed
npm list jest  # or vitest
```

### Low Test Coverage

**Cause**: 일부 코드 경로가 테스트되지 않음

**Solution**:
1. Coverage report 확인: `htmlcov/index.html` (Backend) 또는 `coverage/index.html` (Frontend)
2. 누락된 테스트 케이스 식별
3. Edge cases 및 에러 케이스 추가
4. 테스트 재실행 및 coverage 확인

---

## Test Execution Checklist

### Backend
- [ ] Virtual environment 활성화
- [ ] 테스트 데이터베이스 생성
- [ ] 환경 변수 설정
- [ ] 모든 unit tests 실행 (45+ tests)
- [ ] Test coverage 85%+ 달성
- [ ] 모든 tests 통과 (0 failures)

### Frontend
- [ ] Dependencies 설치 완료
- [ ] 모든 unit tests 실행 (42+ tests)
- [ ] Test coverage 85%+ 달성
- [ ] 모든 tests 통과 (0 failures)

---

## Test Results Summary

### Expected Results
- **Backend**: 45+ tests passed, 0 failures, 85%+ coverage
- **Frontend**: 42+ tests passed, 0 failures, 85%+ coverage
- **Total Test Time**: 8-15 seconds (Backend + Frontend)

### Test Report Locations
- **Backend Coverage**: `backend/htmlcov/index.html`
- **Frontend Coverage**: `frontend/coverage/index.html`
- **Test Logs**: Console output

---

## Next Steps

After successful unit test execution:
1. Review test coverage reports
2. Address any failing tests
3. Proceed to integration tests (see `integration-test-instructions.md`)
4. Run performance tests if applicable (see `performance-test-instructions.md`)

---

## Common Warnings (Acceptable)

### Backend
- `DeprecationWarning: pkg_resources is deprecated`: 무시 가능
- `PytestUnknownMarkWarning`: Mark 등록 필요하지만 테스트 실행에는 영향 없음

### Frontend
- `console.error` in tests: 의도적인 에러 테스트 케이스
- `act() warning`: React 18 비동기 업데이트 경고 (무시 가능)
