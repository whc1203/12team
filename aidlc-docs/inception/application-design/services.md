# Service Layer Design

## 개요

Service Layer는 비즈니스 로직을 캡슐화하고 API Layer와 Data Access Layer 사이의 중간 계층 역할을 합니다.

**아키텍처 결정**: Service Layer Pattern 채택
- 별도의 Service 레이어로 비즈니스 로직 분리
- API Layer는 요청/응답 처리에만 집중
- Service Layer는 비즈니스 규칙 및 오케스트레이션 담당

---

## Service Layer 필요성 평가

### 채택 이유

1. **비즈니스 로직 분리**
   - API 핸들러에서 비즈니스 로직을 분리하여 재사용성 향상
   - 테스트 용이성 증대

2. **복잡한 오케스트레이션**
   - 주문 생성 시 여러 단계의 검증 및 처리 필요
   - 테이블 세션 종료 시 주문 내역 아카이빙 등 복잡한 로직

3. **트랜잭션 관리**
   - 여러 데이터베이스 작업을 하나의 트랜잭션으로 묶어 처리
   - 데이터 일관성 보장

4. **외부 서비스 통합**
   - Cloud Storage, SSE 등 외부 서비스와의 통합 로직 캡슐화

---

## Service 목록

### 1. Auth Service
**책임**: 인증 및 인가 처리

**주요 기능**:
- JWT 토큰 생성 및 검증
- 비밀번호 해싱 및 검증
- 테이블 및 관리자 인증
- 세션 관리

**의존성**:
- Database (Store, Admin, Table, TableSession 테이블)
- JWT 라이브러리
- bcrypt 라이브러리

---

### 2. Order Service
**책임**: 주문 관련 비즈니스 로직 처리

**주요 기능**:
- 주문 생성 및 검증
- 주문 상태 관리
- 주문 조회 및 필터링
- 주문 삭제 및 총액 계산

**의존성**:
- Database (Order, OrderItem 테이블)
- Menu Service (메뉴 정보 조회)
- Table Service (테이블 정보 조회)
- SSE Service (실시간 이벤트 발생)

**오케스트레이션 로직**:
- 주문 생성 시: 메뉴 검증 → 재고 확인 (미구현) → 주문 저장 → SSE 이벤트 발생
- 주문 상태 변경 시: 상태 업데이트 → SSE 이벤트 발생

---

### 3. Menu Service
**책임**: 메뉴 관련 비즈니스 로직 처리

**주요 기능**:
- 메뉴 CRUD 작업
- 카테고리 관리
- 메뉴 노출 순서 관리
- 메뉴 데이터 검증

**의존성**:
- Database (MenuItem, MenuCategory 테이블)
- Storage Service (이미지 업로드/삭제)

**오케스트레이션 로직**:
- 메뉴 생성 시: 데이터 검증 → 이미지 업로드 → 메뉴 저장
- 메뉴 삭제 시: 메뉴 삭제 → 이미지 삭제

---

### 4. Table Service
**책임**: 테이블 및 세션 관련 비즈니스 로직 처리

**주요 기능**:
- 테이블 생성 및 설정
- 테이블 세션 라이프사이클 관리
- 테이블별 주문 집계
- 과거 주문 내역 관리

**의존성**:
- Database (Table, TableSession, OrderHistory 테이블)
- Order Service (주문 조회)
- Auth Service (비밀번호 해싱)

**오케스트레이션 로직**:
- 테이블 세션 종료 시: 현재 주문 조회 → OrderHistory로 이동 → 세션 종료 → 테이블 리셋

---

### 5. SSE Service
**책임**: Server-Sent Events 실시간 통신 처리

**주요 기능**:
- SSE 연결 관리
- 실시간 주문 이벤트 브로드캐스트
- 클라이언트 연결 상태 추적
- 이벤트 큐 관리

**의존성**:
- 없음 (독립적인 서비스)

**이벤트 타입**:
- `new_order`: 신규 주문 생성
- `status_change`: 주문 상태 변경
- `order_deleted`: 주문 삭제

---

### 6. Storage Service
**책임**: 파일 저장소 통합 및 관리

**주요 기능**:
- 이미지 파일 업로드
- 이미지 URL 생성
- 파일 삭제
- Cloud Storage SDK 통합

**의존성**:
- Cloud Storage SDK (AWS S3, Google Cloud Storage 등)

---

## Service 간 상호작용 패턴

### 패턴 1: 직접 호출 (Direct Call)
**사용 사례**: 단순한 데이터 조회 또는 단일 작업

```
API Layer → Service A → Database
```

**예시**:
- Menu Service의 `get_menus()` 호출
- Auth Service의 `verify_jwt_token()` 호출

---

### 패턴 2: 서비스 체이닝 (Service Chaining)
**사용 사례**: 여러 서비스의 순차적 호출이 필요한 경우

```
API Layer → Service A → Service B → Service C → Database
```

**예시**:
- 주문 생성: API → Order Service → Menu Service (메뉴 검증) → Database → SSE Service (이벤트 발생)

---

### 패턴 3: 이벤트 기반 (Event-Driven)
**사용 사례**: 비동기 처리 또는 느슨한 결합이 필요한 경우

```
Service A → Event → SSE Service → Clients
```

**예시**:
- 주문 상태 변경: Order Service → SSE Event → Admin UI (실시간 업데이트)

---

## 주요 오케스트레이션 시나리오

### 시나리오 1: 주문 생성 (Order Creation)

**참여 서비스**: Order Service, Menu Service, Table Service, SSE Service

**흐름**:
1. **API Layer**: 주문 요청 수신 및 JWT 검증
2. **Order Service**: 주문 데이터 검증
3. **Menu Service**: 메뉴 ID 검증 및 가격 조회
4. **Order Service**: 총액 계산
5. **Table Service**: 테이블 세션 확인
6. **Order Service**: 주문 데이터베이스 저장 (트랜잭션)
7. **SSE Service**: 신규 주문 이벤트 브로드캐스트
8. **API Layer**: 주문 번호 및 총액 반환

**트랜잭션 범위**: 4-6단계 (주문 저장까지)

---

### 시나리오 2: 테이블 세션 종료 (Complete Table Session)

**참여 서비스**: Table Service, Order Service

**흐름**:
1. **API Layer**: 세션 종료 요청 수신 및 JWT 검증
2. **Table Service**: 테이블 정보 조회
3. **Order Service**: 현재 세션의 모든 주문 조회
4. **Table Service**: 주문 내역을 OrderHistory로 이동 (트랜잭션)
5. **Table Service**: 테이블 세션 종료
6. **Table Service**: 테이블 현재 주문 목록 및 총액 리셋
7. **API Layer**: 성공 응답 반환

**트랜잭션 범위**: 4-6단계 (모든 데이터 이동 및 리셋)

---

### 시나리오 3: 메뉴 등록 (Menu Creation)

**참여 서비스**: Menu Service, Storage Service

**흐름**:
1. **API Layer**: 메뉴 등록 요청 수신 및 JWT 검증
2. **Menu Service**: 메뉴 데이터 검증
3. **Storage Service**: 이미지 파일 검증
4. **Storage Service**: 이미지를 Cloud Storage에 업로드
5. **Storage Service**: 이미지 URL 반환
6. **Menu Service**: 메뉴 데이터베이스 저장 (이미지 URL 포함)
7. **API Layer**: 생성된 메뉴 정보 반환

**트랜잭션 범위**: 6단계 (메뉴 저장)

**롤백 처리**: 메뉴 저장 실패 시 업로드된 이미지 삭제

---

### 시나리오 4: 주문 상태 변경 (Order Status Update)

**참여 서비스**: Order Service, SSE Service

**흐름**:
1. **API Layer**: 상태 변경 요청 수신 및 JWT 검증
2. **Order Service**: 주문 존재 여부 확인
3. **Order Service**: 상태 검증 (대기중/준비중/완료)
4. **Order Service**: 주문 상태 업데이트 (트랜잭션)
5. **SSE Service**: 상태 변경 이벤트 브로드캐스트
6. **API Layer**: 업데이트된 주문 정보 반환

**트랜잭션 범위**: 4단계 (상태 업데이트)

---

## Service 호출 규칙

### 1. 단방향 의존성
- Service는 다른 Service를 호출할 수 있지만, 순환 의존성은 금지
- 의존성 방향: Order Service → Menu Service (O)
- 역방향 호출: Menu Service → Order Service (X)

### 2. API Layer는 Service만 호출
- API Layer는 직접 Database에 접근하지 않음
- 모든 비즈니스 로직은 Service Layer에서 처리

### 3. Service는 Database 직접 접근 가능
- Service는 ORM 또는 Raw SQL을 사용하여 Database에 직접 접근
- Repository Pattern은 사용하지 않음 (Direct Database Access)

### 4. 트랜잭션 관리는 Service에서
- 여러 데이터베이스 작업을 하나의 트랜잭션으로 묶어 처리
- 트랜잭션 범위는 Service 메서드 내에서 관리

---

## 에러 처리 전략

### Service Layer 에러 처리

**에러 타입**:
- `ValidationError`: 입력 데이터 검증 실패
- `NotFoundError`: 리소스를 찾을 수 없음
- `AuthenticationError`: 인증 실패
- `AuthorizationError`: 권한 부족
- `DatabaseError`: 데이터베이스 작업 실패
- `ExternalServiceError`: 외부 서비스 (Cloud Storage, SSE) 오류

**에러 전파**:
- Service에서 발생한 에러는 API Layer로 전파
- API Layer에서 적절한 HTTP 상태 코드로 변환

**예시**:
```python
# Service Layer
def create_order(session_id, items):
    try:
        # 메뉴 검증
        validate_menu_items(items)
        # 주문 생성
        order = save_order(session_id, items)
        # SSE 이벤트 발생
        broadcast_order_event(order)
        return order
    except ValidationError as e:
        raise ValidationError(f"Invalid order data: {str(e)}")
    except DatabaseError as e:
        log_error(e)
        raise DatabaseError("Failed to create order")

# API Layer
@app.post("/api/customer/orders")
def create_order_endpoint(request):
    try:
        order = order_service.create_order(request.session_id, request.items)
        return {"order_id": order.id, "order_number": order.number}
    except ValidationError as e:
        return JSONResponse(status_code=400, content={"error": str(e)})
    except DatabaseError as e:
        return JSONResponse(status_code=500, content={"error": "Internal server error"})
```

---

## 트랜잭션 관리

### 트랜잭션 범위

**원칙**: 데이터 일관성이 필요한 작업은 하나의 트랜잭션으로 묶음

**예시 1: 주문 생성**
```python
@transaction
def create_order(session_id, items):
    # 1. Order 레코드 생성
    order = Order.create(session_id=session_id)
    
    # 2. OrderItem 레코드 생성 (여러 개)
    for item in items:
        OrderItem.create(order_id=order.id, menu_id=item.menu_id, quantity=item.quantity)
    
    # 3. 커밋 (트랜잭션 종료)
    return order
```

**예시 2: 테이블 세션 종료**
```python
@transaction
def complete_session(table_id):
    # 1. 현재 세션 조회
    session = TableSession.get_active(table_id)
    
    # 2. 주문 내역 조회
    orders = Order.get_by_session(session.id)
    
    # 3. OrderHistory로 이동
    for order in orders:
        OrderHistory.create(session_id=session.id, order_id=order.id, archived_data=order.to_json())
    
    # 4. 세션 종료
    session.end_time = now()
    session.is_active = False
    session.save()
    
    # 5. 커밋 (트랜잭션 종료)
    return True
```

---

## 성능 최적화

### 1. 캐싱
- **메뉴 데이터**: Redis 등을 사용하여 자주 조회되는 메뉴 데이터 캐싱
- **캐시 무효화**: 메뉴 수정/삭제 시 캐시 무효화

### 2. 비동기 처리
- **SSE 이벤트**: 비동기로 처리하여 API 응답 시간 단축
- **이미지 업로드**: 비동기 업로드 고려 (선택사항)

### 3. 데이터베이스 최적화
- **인덱싱**: 자주 조회되는 컬럼에 인덱스 생성
- **Connection Pooling**: 데이터베이스 연결 풀 사용
- **쿼리 최적화**: N+1 문제 방지, JOIN 최적화

---

## 테스트 전략

### Unit Test
- 각 Service 메서드의 단위 테스트
- Mock 객체를 사용하여 의존성 격리
- 비즈니스 로직 검증

### Integration Test
- Service 간 상호작용 테스트
- 데이터베이스 통합 테스트
- 트랜잭션 롤백 테스트

### E2E Test
- 전체 시나리오 테스트 (API → Service → Database)
- 실제 환경과 유사한 테스트 환경 구성

---

## Service Layer 구현 가이드

### Python (Django/Flask)

**디렉토리 구조**:
```
app/
├── services/
│   ├── __init__.py
│   ├── auth_service.py
│   ├── order_service.py
│   ├── menu_service.py
│   ├── table_service.py
│   ├── sse_service.py
│   └── storage_service.py
├── api/
│   ├── customer_api.py
│   └── admin_api.py
└── models/
    ├── store.py
    ├── table.py
    ├── menu.py
    └── order.py
```

**Service 클래스 예시**:
```python
# services/order_service.py
class OrderService:
    def __init__(self, db_session):
        self.db = db_session
    
    def create_order(self, session_id, items):
        # 비즈니스 로직 구현
        pass
    
    def get_orders_by_session(self, session_id):
        # 비즈니스 로직 구현
        pass
```

---

## 의존성 주입 (Dependency Injection)

**원칙**: Service는 생성자를 통해 의존성을 주입받음

**예시**:
```python
# Service 생성
db_session = get_db_session()
menu_service = MenuService(db_session)
sse_service = SSEService()
order_service = OrderService(db_session, menu_service, sse_service)

# API에서 사용
@app.post("/api/customer/orders")
def create_order_endpoint(request):
    order = order_service.create_order(request.session_id, request.items)
    return {"order_id": order.id}
```

---

## 요약

| Service | 주요 책임 | 의존 Service | 외부 의존성 |
|---------|----------|-------------|------------|
| Auth Service | 인증/인가 | 없음 | JWT, bcrypt |
| Order Service | 주문 관리 | Menu, Table, SSE | Database |
| Menu Service | 메뉴 관리 | Storage | Database |
| Table Service | 테이블/세션 관리 | Order, Auth | Database |
| SSE Service | 실시간 통신 | 없음 | 없음 |
| Storage Service | 파일 저장소 | 없음 | Cloud Storage SDK |

**Service Layer의 핵심 가치**:
- 비즈니스 로직의 중앙 집중화
- 재사용성 및 테스트 용이성
- 복잡한 오케스트레이션 처리
- 트랜잭션 관리 및 데이터 일관성 보장
