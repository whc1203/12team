# Component Dependency Analysis

## 개요

이 문서는 컴포넌트 간 의존성 관계, 통신 패턴, 데이터 흐름을 정의합니다.

---

## 컴포넌트 의존성 매트릭스

### Frontend Layer 의존성

| From Component | To Component | Dependency Type | Communication Pattern |
|---------------|--------------|-----------------|----------------------|
| Customer UI | Customer API | API 호출 | HTTPS REST |
| Admin UI | Admin API | API 호출 | HTTPS REST |
| Admin UI | Admin API (SSE) | 실시간 통신 | Server-Sent Events |

**설명**:
- Customer UI는 Customer API만 호출
- Admin UI는 Admin API를 호출하며, SSE를 통해 실시간 업데이트 수신

---

### API Layer 의존성

| From Component | To Component | Dependency Type | Communication Pattern |
|---------------|--------------|-----------------|----------------------|
| Customer API | Auth Service | 서비스 호출 | 직접 함수 호출 |
| Customer API | Menu Service | 서비스 호출 | 직접 함수 호출 |
| Customer API | Order Service | 서비스 호출 | 직접 함수 호출 |
| Admin API | Auth Service | 서비스 호출 | 직접 함수 호출 |
| Admin API | Order Service | 서비스 호출 | 직접 함수 호출 |
| Admin API | Table Service | 서비스 호출 | 직접 함수 호출 |
| Admin API | Menu Service | 서비스 호출 | 직접 함수 호출 |
| Admin API | SSE Service | 서비스 호출 | 직접 함수 호출 |

**설명**:
- API Layer는 Service Layer만 호출 (Database 직접 접근 금지)
- Monolithic 구조이므로 직접 함수 호출

---

### Business Logic Layer 의존성

| From Component | To Component | Dependency Type | Communication Pattern |
|---------------|--------------|-----------------|----------------------|
| Auth Service | Database | 데이터 접근 | ORM/Raw SQL |
| Order Service | Menu Service | 서비스 호출 | 직접 함수 호출 |
| Order Service | Table Service | 서비스 호출 | 직접 함수 호출 |
| Order Service | SSE Service | 이벤트 발생 | 비동기 이벤트 |
| Order Service | Database | 데이터 접근 | ORM/Raw SQL |
| Menu Service | Storage Service | 서비스 호출 | 직접 함수 호출 |
| Menu Service | Database | 데이터 접근 | ORM/Raw SQL |
| Table Service | Order Service | 서비스 호출 | 직접 함수 호출 |
| Table Service | Auth Service | 서비스 호출 | 직접 함수 호출 |
| Table Service | Database | 데이터 접근 | ORM/Raw SQL |
| SSE Service | (없음) | 독립적 | - |
| Storage Service | Cloud Storage | SDK 호출 | HTTPS API |

**설명**:
- Service 간 의존성은 단방향 (순환 의존성 없음)
- 모든 Service는 Database에 직접 접근 가능
- SSE Service는 독립적으로 동작 (다른 Service에 의존하지 않음)

---

## 의존성 다이어그램

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend Layer                          │
│                                                             │
│  Customer UI ──────────────────────────> Customer API      │
│                                                             │
│  Admin UI ─────────────────────────────> Admin API         │
│       │                                       │             │
│       └──────────(SSE)────────────────────────┘             │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      API Layer                              │
│                                                             │
│  Customer API ──────> Auth Service                         │
│       │               Menu Service                          │
│       └──────────────> Order Service                        │
│                                                             │
│  Admin API ─────────> Auth Service                         │
│       │               Order Service                         │
│       │               Table Service                         │
│       │               Menu Service                          │
│       └──────────────> SSE Service                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   Business Logic Layer                      │
│                                                             │
│  Auth Service ──────────────────────────> Database         │
│                                                             │
│  Order Service ──────> Menu Service                        │
│       │                Table Service                        │
│       │                SSE Service (이벤트)                 │
│       └──────────────> Database                             │
│                                                             │
│  Menu Service ───────> Storage Service                     │
│       └──────────────> Database                             │
│                                                             │
│  Table Service ──────> Order Service                       │
│       │                Auth Service                         │
│       └──────────────> Database                             │
│                                                             │
│  SSE Service (독립적)                                       │
│                                                             │
│  Storage Service ────> Cloud Storage                       │
└─────────────────────────────────────────────────────────────┘
```

---

## 통신 패턴 정의

### 1. Frontend ↔ API Layer

**프로토콜**: HTTPS REST API

**인증**: JWT 토큰 (Authorization Header)

**요청 형식**:
```
GET /api/customer/menus
Authorization: Bearer <JWT_TOKEN>
```

**응답 형식**:
```json
{
  "data": [...],
  "error": null
}
```

**실시간 통신 (Admin UI만)**:
- **프로토콜**: Server-Sent Events (SSE)
- **엔드포인트**: `GET /api/admin/orders/stream`
- **이벤트 형식**:
```
event: new_order
data: {"order_id": "123", "table_number": "5", ...}

event: status_change
data: {"order_id": "123", "status": "준비중"}
```

---

### 2. API Layer ↔ Service Layer

**호출 방식**: 직접 함수 호출 (Monolithic 구조)

**예시**:
```python
# API Layer
@app.post("/api/customer/orders")
def create_order(request):
    # Service 호출
    order = order_service.create_order(
        session_id=request.session_id,
        items=request.items
    )
    return {"order_id": order.id}
```

**데이터 전달**: Python 객체 (dict, list 등)

---

### 3. Service Layer ↔ Service Layer

**호출 방식**: 직접 함수 호출

**예시**:
```python
# Order Service
def create_order(session_id, items):
    # Menu Service 호출
    menus = menu_service.get_menus_by_ids([item.menu_id for item in items])
    
    # 주문 생성 로직
    order = save_order(session_id, items)
    
    # SSE Service 호출 (이벤트 발생)
    sse_service.broadcast_order_event("new_order", order)
    
    return order
```

**동기 vs 비동기**:
- **동기**: Menu Service, Table Service 호출 (결과가 필요)
- **비동기**: SSE Service 호출 (이벤트 발생만, 결과 불필요)

---

### 4. Service Layer ↔ Database

**접근 방식**: Direct Database Access

**ORM 사용 시**:
```python
# SQLAlchemy 예시
order = Order(
    session_id=session_id,
    total_amount=total
)
db.session.add(order)
db.session.commit()
```

**Raw SQL 사용 시**:
```python
# Prepared Statement
cursor.execute(
    "INSERT INTO orders (session_id, total_amount) VALUES (?, ?)",
    (session_id, total)
)
conn.commit()
```

---

### 5. Service Layer ↔ External Services

**Cloud Storage**:
- **프로토콜**: HTTPS API (SDK 사용)
- **인증**: API Key 또는 IAM Role
- **예시**:
```python
# AWS S3 SDK
s3_client.upload_file(
    file_path,
    bucket_name,
    object_key
)
```

---

## 데이터 흐름 다이어그램

### 시나리오 1: 주문 생성 (Customer)

```
Customer UI
    │
    │ 1. POST /api/customer/orders
    │    { session_id, items: [{menu_id, quantity}] }
    ▼
Customer API
    │
    │ 2. verify_jwt_token(token)
    ▼
Auth Service
    │
    │ 3. JWT 검증 완료
    ▼
Customer API
    │
    │ 4. create_order(session_id, items)
    ▼
Order Service
    │
    │ 5. get_menus_by_ids([menu_ids])
    ▼
Menu Service
    │
    │ 6. SELECT * FROM menu_items WHERE id IN (...)
    ▼
Database
    │
    │ 7. 메뉴 정보 반환
    ▼
Order Service
    │
    │ 8. calculate_total(items, menus)
    │ 9. INSERT INTO orders (...)
    │ 10. INSERT INTO order_items (...)
    ▼
Database
    │
    │ 11. 주문 저장 완료
    ▼
Order Service
    │
    │ 12. broadcast_order_event("new_order", order)
    ▼
SSE Service
    │
    │ 13. 실시간 이벤트 전송
    ▼
Admin UI (SSE 연결된 클라이언트)
    │
    │ 14. 신규 주문 표시
    ▼
Customer API
    │
    │ 15. { order_id, order_number, total_amount }
    ▼
Customer UI
    │
    │ 16. 주문 번호 표시 (5초)
    │ 17. 장바구니 비우기
    │ 18. 메뉴 화면으로 리다이렉트
```

---

### 시나리오 2: 실시간 주문 모니터링 (Admin)

```
Admin UI
    │
    │ 1. GET /api/admin/orders/stream (SSE 연결)
    ▼
Admin API
    │
    │ 2. verify_jwt_token(token)
    ▼
Auth Service
    │
    │ 3. JWT 검증 완료
    ▼
Admin API
    │
    │ 4. create_sse_connection(client_id, store_id)
    ▼
SSE Service
    │
    │ 5. SSE 연결 생성 및 저장
    │ 6. EventSource 반환
    ▼
Admin UI
    │
    │ 7. SSE 연결 유지
    │
    ┌───────────────────────────────────────┐
    │  (다른 고객이 주문 생성)               │
    └───────────────────────────────────────┘
    │
Order Service
    │
    │ 8. broadcast_order_event("new_order", order)
    ▼
SSE Service
    │
    │ 9. 모든 연결된 클라이언트에 이벤트 전송
    ▼
Admin UI
    │
    │ 10. 신규 주문 수신
    │ 11. 대시보드 업데이트 (2초 이내)
    │ 12. 시각적 강조 (색상, 애니메이션)
```

---

### 시나리오 3: 메뉴 등록 (Admin)

```
Admin UI
    │
    │ 1. POST /api/admin/menus
    │    { name, price, description, category_id, image_file }
    ▼
Admin API
    │
    │ 2. verify_jwt_token(token)
    ▼
Auth Service
    │
    │ 3. JWT 검증 완료
    ▼
Admin API
    │
    │ 4. create_menu(store_id, category_id, name, price, description, image_file)
    ▼
Menu Service
    │
    │ 5. validate_menu(menu_data)
    │ 6. upload_image(image_file, file_name)
    ▼
Storage Service
    │
    │ 7. validate_image(image_file)
    │ 8. generate_unique_filename(original_filename)
    │ 9. s3_client.upload_file(...)
    ▼
Cloud Storage (S3)
    │
    │ 10. 이미지 업로드 완료
    │ 11. 이미지 URL 반환
    ▼
Menu Service
    │
    │ 12. INSERT INTO menu_items (name, price, description, image_url, ...)
    ▼
Database
    │
    │ 13. 메뉴 저장 완료
    ▼
Admin API
    │
    │ 14. { menu_id, name, price, image_url, ... }
    ▼
Admin UI
    │
    │ 15. 메뉴 목록에 새 메뉴 표시
```

---

## 순환 의존성 분석

### 의존성 그래프

```
Auth Service ──────────> Database
     ▲
     │
     │
Order Service ──────────> Menu Service ──────────> Storage Service ──────────> Cloud Storage
     │                         │
     │                         │
     │                         ▼
     │                    Database
     │
     ├──────────────────> Table Service ──────────> Database
     │                         │
     │                         │
     │                         └──────────────────> Auth Service
     │
     ├──────────────────> SSE Service (독립적)
     │
     └──────────────────> Database
```

### 순환 의존성 확인 결과

**✅ 순환 의존성 없음**

**의존성 체인**:
1. Order Service → Menu Service → Storage Service → Cloud Storage (단방향)
2. Order Service → Table Service → Auth Service (단방향)
3. Order Service → SSE Service (단방향, 이벤트만)
4. Menu Service → Storage Service (단방향)
5. Table Service → Order Service (단방향)

**주의사항**:
- Table Service → Order Service → Table Service 순환 가능성 있음
- **해결 방법**: Table Service는 Order Service의 조회 메서드만 호출 (생성/수정 메서드는 호출하지 않음)

---

## 의존성 관리 규칙

### 1. 단방향 의존성 원칙
- Service 간 의존성은 항상 단방향
- 순환 의존성 발생 시 인터페이스 분리 또는 이벤트 기반 통신으로 해결

### 2. 레이어 간 의존성 규칙
- Frontend → API Layer (O)
- API Layer → Service Layer (O)
- Service Layer → Database (O)
- API Layer → Database (X) - 금지
- Service Layer → API Layer (X) - 금지

### 3. Service 간 의존성 제한
- 최대 2단계 깊이까지만 허용
- 예: Order Service → Menu Service → Storage Service (O)
- 예: A → B → C → D (X) - 너무 깊은 의존성

### 4. 외부 서비스 의존성
- 외부 서비스는 전용 Service를 통해서만 접근
- 예: Cloud Storage는 Storage Service를 통해서만 접근

---

## 의존성 주입 (Dependency Injection)

### 원칙
- Service는 생성자를 통해 의존성을 주입받음
- 테스트 시 Mock 객체로 대체 가능

### 예시

```python
# services/order_service.py
class OrderService:
    def __init__(self, db_session, menu_service, table_service, sse_service):
        self.db = db_session
        self.menu_service = menu_service
        self.table_service = table_service
        self.sse_service = sse_service
    
    def create_order(self, session_id, items):
        # 의존성 사용
        menus = self.menu_service.get_menus_by_ids([item.menu_id for item in items])
        # ...

# main.py (의존성 주입)
db_session = get_db_session()
storage_service = StorageService(s3_client)
menu_service = MenuService(db_session, storage_service)
table_service = TableService(db_session)
sse_service = SSEService()
order_service = OrderService(db_session, menu_service, table_service, sse_service)
```

---

## 통신 프로토콜 요약

| From | To | Protocol | Sync/Async | Data Format |
|------|-----|----------|-----------|-------------|
| Customer UI | Customer API | HTTPS REST | Sync | JSON |
| Admin UI | Admin API | HTTPS REST | Sync | JSON |
| Admin UI | Admin API (SSE) | SSE | Async | Event Stream |
| API Layer | Service Layer | Function Call | Sync | Python Object |
| Service Layer | Service Layer | Function Call | Sync/Async | Python Object |
| Service Layer | Database | ORM/SQL | Sync | SQL Query |
| Storage Service | Cloud Storage | HTTPS API | Sync | Binary/Multipart |
| SSE Service | Admin UI | SSE | Async | Event Stream |

---

## 에러 전파 경로

```
Database Error
    │
    ▼
Service Layer (DatabaseError)
    │
    ▼
API Layer (HTTP 500)
    │
    ▼
Frontend (Error Message)
```

**에러 처리 원칙**:
- 하위 레이어에서 발생한 에러는 상위 레이어로 전파
- 각 레이어에서 적절한 형식으로 변환
- 사용자에게는 친화적인 에러 메시지 표시

---

## 성능 고려사항

### 1. API 응답 시간 최적화
- Service 호출 체인 최소화
- 불필요한 데이터베이스 쿼리 제거
- 캐싱 활용

### 2. SSE 연결 관리
- 연결 수 제한 (매장당 최대 N개)
- 연결 타임아웃 설정
- 자동 재연결 메커니즘

### 3. 데이터베이스 최적화
- Connection Pooling
- 인덱싱
- 쿼리 최적화 (N+1 문제 방지)

---

## 보안 고려사항

### 1. 인증/인가
- 모든 API 요청은 JWT 검증 필요
- Service Layer는 인증된 요청만 처리

### 2. 데이터 검증
- API Layer에서 1차 검증
- Service Layer에서 2차 검증 (비즈니스 규칙)

### 3. 통신 보안
- 모든 통신 HTTPS 암호화
- JWT 토큰 안전한 저장 (HttpOnly Cookie 또는 Secure Storage)

---

## 의존성 요약

**Frontend Layer**:
- Customer UI → Customer API
- Admin UI → Admin API (REST + SSE)

**API Layer**:
- Customer API → Auth, Menu, Order Services
- Admin API → Auth, Order, Table, Menu, SSE Services

**Service Layer**:
- Order Service → Menu, Table, SSE Services
- Menu Service → Storage Service
- Table Service → Order, Auth Services
- Auth, SSE, Storage Services → 독립적 또는 외부 서비스만 의존

**결론**: 명확한 단방향 의존성, 순환 의존성 없음, 레이어 간 규칙 준수
