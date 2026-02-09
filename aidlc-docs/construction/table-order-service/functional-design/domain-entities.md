# Domain Entities - Table Order Service

## 개요

Table Order Service의 도메인 엔티티, 속성, 관계를 정의합니다.

**설계 원칙**:
- 정규화된 데이터 모델
- 명확한 엔티티 관계
- 비즈니스 규칙 반영
- 확장 가능한 구조

---

## 엔티티 목록

### 1. Store (매장)
**목적**: 매장 정보 관리

**속성**:
- `id` (PK): UUID - 매장 고유 식별자
- `store_identifier`: String (Unique) - 매장 식별자 (로그인용)
- `name`: String - 매장명
- `created_at`: Timestamp - 생성 시각
- `updated_at`: Timestamp - 수정 시각

**관계**:
- 1:N → Admin (한 매장은 여러 관리자를 가질 수 있음)
- 1:N → Table (한 매장은 여러 테이블을 가질 수 있음)
- 1:N → MenuCategory (한 매장은 여러 카테고리를 가질 수 있음)

---

### 2. Admin (관리자)
**목적**: 관리자 계정 정보 관리

**속성**:
- `id` (PK): UUID - 관리자 고유 식별자
- `store_id` (FK): UUID - 매장 ID
- `username`: String (Unique within store) - 사용자명
- `password_hash`: String - bcrypt 해싱된 비밀번호
- `created_at`: Timestamp - 생성 시각
- `updated_at`: Timestamp - 수정 시각

**관계**:
- N:1 → Store (여러 관리자는 한 매장에 속함)

**제약 조건**:
- `username`은 매장 내에서 고유해야 함
- `password_hash`는 bcrypt 10 rounds 이상

---

### 3. Table (테이블)
**목적**: 테이블 정보 및 설정 관리

**속성**:
- `id` (PK): UUID - 테이블 고유 식별자
- `store_id` (FK): UUID - 매장 ID
- `table_number`: String - 테이블 번호 (숫자만)
- `password_hash`: String - bcrypt 해싱된 비밀번호
- `created_at`: Timestamp - 생성 시각
- `updated_at`: Timestamp - 수정 시각

**관계**:
- N:1 → Store (여러 테이블은 한 매장에 속함)
- 1:N → TableSession (한 테이블은 여러 세션을 가질 수 있음)

**제약 조건**:
- `table_number`는 매장 내에서 고유해야 함
- `table_number`는 숫자만 허용

---

### 4. TableSession (테이블 세션)
**목적**: 테이블 이용 세션 관리

**속성**:
- `id` (PK): UUID - 세션 고유 식별자
- `table_id` (FK): UUID - 테이블 ID
- `session_start_time`: Timestamp - 세션 시작 시각
- `session_end_time`: Timestamp (Nullable) - 세션 종료 시각
- `is_active`: Boolean - 활성 상태 (true: 진행 중, false: 종료됨)
- `created_at`: Timestamp - 생성 시각

**관계**:
- N:1 → Table (여러 세션은 한 테이블에 속함)
- 1:N → Order (한 세션은 여러 주문을 가질 수 있음)

**제약 조건**:
- 한 테이블은 동시에 하나의 활성 세션만 가질 수 있음 (is_active = true)
- `session_end_time`은 `session_start_time`보다 나중이어야 함

---

### 5. MenuCategory (메뉴 카테고리)
**목적**: 메뉴 카테고리 관리

**속성**:
- `id` (PK): UUID - 카테고리 고유 식별자
- `store_id` (FK): UUID - 매장 ID
- `name`: String - 카테고리명
- `display_order`: Integer - 노출 순서
- `created_at`: Timestamp - 생성 시각
- `updated_at`: Timestamp - 수정 시각

**관계**:
- N:1 → Store (여러 카테고리는 한 매장에 속함)
- 1:N → MenuItem (한 카테고리는 여러 메뉴를 가질 수 있음)

**제약 조건**:
- `name`은 매장 내에서 고유해야 함
- `display_order`는 0 이상

---

### 6. MenuItem (메뉴 아이템)
**목적**: 메뉴 정보 관리

**속성**:
- `id` (PK): UUID - 메뉴 고유 식별자
- `store_id` (FK): UUID - 매장 ID
- `category_id` (FK): UUID - 카테고리 ID
- `name`: String - 메뉴명
- `price`: Decimal(10, 2) - 가격 (양수만)
- `description`: Text - 메뉴 설명
- `image_url`: String - 이미지 URL (Cloud Storage)
- `display_order`: Integer - 노출 순서
- `is_available`: Boolean - 품절 여부 (true: 판매 가능, false: 품절)
- `created_at`: Timestamp - 생성 시각
- `updated_at`: Timestamp - 수정 시각

**관계**:
- N:1 → Store (여러 메뉴는 한 매장에 속함)
- N:1 → MenuCategory (여러 메뉴는 한 카테고리에 속함)
- 1:N → OrderItem (한 메뉴는 여러 주문 아이템에 포함될 수 있음)

**제약 조건**:
- `price`는 양수만 허용 (> 0)
- `display_order`는 0 이상
- 이미지 업로드 실패 시 기본 이미지 URL 사용

---

### 7. Order (주문)
**목적**: 주문 정보 관리

**속성**:
- `id` (PK): UUID - 주문 고유 식별자
- `store_id` (FK): UUID - 매장 ID
- `table_id` (FK): UUID - 테이블 ID
- `session_id` (FK): UUID - 세션 ID
- `order_number`: String - 주문 번호 (날짜 기반: YYYYMMDD-NNN)
- `total_amount`: Decimal(10, 2) - 총 금액
- `status`: Enum - 주문 상태 (대기중, 준비중, 완료)
- `created_at`: Timestamp - 주문 생성 시각
- `updated_at`: Timestamp - 수정 시각

**관계**:
- N:1 → Store (여러 주문은 한 매장에 속함)
- N:1 → Table (여러 주문은 한 테이블에 속함)
- N:1 → TableSession (여러 주문은 한 세션에 속함)
- 1:N → OrderItem (한 주문은 여러 주문 아이템을 가질 수 있음)

**제약 조건**:
- `order_number`는 매장 내에서 고유해야 함
- `order_number` 형식: YYYYMMDD-NNN (예: 20260209-001)
- `total_amount`는 0 이상
- `status`는 선형 전이만 허용 (대기중 → 준비중 → 완료)

**상태 전이 규칙**:
- 대기중 → 준비중 (허용)
- 준비중 → 완료 (허용)
- 대기중 → 완료 (불허)
- 역방향 전이 (불허)

---

### 8. OrderItem (주문 아이템)
**목적**: 주문 내 메뉴 아이템 정보 관리

**속성**:
- `id` (PK): UUID - 주문 아이템 고유 식별자
- `order_id` (FK): UUID - 주문 ID
- `menu_id` (FK): UUID - 메뉴 ID
- `menu_name_snapshot`: String - 주문 시점 메뉴명 (스냅샷)
- `price_snapshot`: Decimal(10, 2) - 주문 시점 가격 (스냅샷)
- `quantity`: Integer - 수량
- `subtotal`: Decimal(10, 2) - 소계 (price_snapshot * quantity)
- `created_at`: Timestamp - 생성 시각

**관계**:
- N:1 → Order (여러 주문 아이템은 한 주문에 속함)
- N:1 → MenuItem (여러 주문 아이템은 한 메뉴를 참조함)

**제약 조건**:
- `quantity`는 양수만 허용 (> 0)
- `subtotal`은 `price_snapshot * quantity`와 일치해야 함
- 메뉴 가격 변경 시 기존 주문의 `price_snapshot`은 유지됨
- 메뉴 삭제 시 `menu_name_snapshot`으로 메뉴명 보존

**스냅샷 이유**:
- 메뉴 가격 변경 시 기존 주문 가격 유지
- 메뉴 삭제 시 주문 내역 보존

---

### 9. OrderHistory (주문 이력)
**목적**: 완료된 세션의 주문 이력 보관

**속성**:
- `id` (PK): UUID - 이력 고유 식별자
- `store_id` (FK): UUID - 매장 ID
- `table_id` (FK): UUID - 테이블 ID
- `session_id` (FK): UUID - 세션 ID
- `order_id` (FK): UUID - 주문 ID
- `order_number`: String - 주문 번호
- `total_amount`: Decimal(10, 2) - 총 금액
- `order_created_at`: Timestamp - 주문 생성 시각
- `session_completed_at`: Timestamp - 세션 종료 시각
- `created_at`: Timestamp - 이력 생성 시각

**관계**:
- N:1 → Store (여러 이력은 한 매장에 속함)
- N:1 → Table (여러 이력은 한 테이블에 속함)
- N:1 → TableSession (여러 이력은 한 세션에 속함)
- N:1 → Order (여러 이력은 한 주문을 참조함)

**제약 조건**:
- `session_completed_at`은 `order_created_at`보다 나중이어야 함
- 세션 종료 시 해당 세션의 모든 주문이 OrderHistory로 이동

**이력 생성 시점**:
- 관리자가 "테이블 이용 완료" 버튼 클릭 시
- 해당 세션의 모든 주문이 OrderHistory로 복사됨
- 원본 Order는 유지되지만 고객 화면에서는 표시되지 않음

---

## 엔티티 관계 다이어그램 (ERD)

```
┌─────────────┐
│   Store     │
│─────────────│
│ id (PK)     │
│ store_id    │
│ name        │
└──────┬──────┘
       │
       │ 1:N
       ├──────────────────────────────────────┐
       │                                      │
       │                                      │
┌──────▼──────┐                      ┌───────▼──────┐
│   Admin     │                      │    Table     │
│─────────────│                      │──────────────│
│ id (PK)     │                      │ id (PK)      │
│ store_id FK │                      │ store_id FK  │
│ username    │                      │ table_number │
│ password    │                      │ password     │
└─────────────┘                      └──────┬───────┘
                                            │
                                            │ 1:N
                                     ┌──────▼──────────┐
                                     │  TableSession   │
                                     │─────────────────│
                                     │ id (PK)         │
                                     │ table_id FK     │
                                     │ start_time      │
                                     │ end_time        │
                                     │ is_active       │
                                     └──────┬──────────┘
                                            │
                                            │ 1:N
                                     ┌──────▼──────────┐
                                     │     Order       │
                                     │─────────────────│
                                     │ id (PK)         │
                                     │ store_id FK     │
                                     │ table_id FK     │
                                     │ session_id FK   │
                                     │ order_number    │
                                     │ total_amount    │
                                     │ status          │
                                     └──────┬──────────┘
                                            │
                                            │ 1:N
                                     ┌──────▼──────────┐
                                     │   OrderItem     │
                                     │─────────────────│
                                     │ id (PK)         │
                                     │ order_id FK     │
                                     │ menu_id FK      │
                                     │ menu_snapshot   │
                                     │ price_snapshot  │
                                     │ quantity        │
                                     │ subtotal        │
                                     └──────┬──────────┘
                                            │
                                            │ N:1
                                     ┌──────▼──────────┐
                                     │   MenuItem      │
                                     │─────────────────│
                                     │ id (PK)         │
                                     │ store_id FK     │
                                     │ category_id FK  │
                                     │ name            │
                                     │ price           │
                                     │ description     │
                                     │ image_url       │
                                     │ display_order   │
                                     │ is_available    │
                                     └──────┬──────────┘
                                            │
                                            │ N:1
                                     ┌──────▼──────────┐
                                     │ MenuCategory    │
                                     │─────────────────│
                                     │ id (PK)         │
                                     │ store_id FK     │
                                     │ name            │
                                     │ display_order   │
                                     └─────────────────┘

┌─────────────────┐
│ OrderHistory    │
│─────────────────│
│ id (PK)         │
│ store_id FK     │
│ table_id FK     │
│ session_id FK   │
│ order_id FK     │
│ order_number    │
│ total_amount    │
│ order_created   │
│ session_end     │
└─────────────────┘
```

---

## 관계 요약

| 부모 엔티티 | 자식 엔티티 | 관계 타입 | 설명 |
|------------|------------|----------|------|
| Store | Admin | 1:N | 한 매장은 여러 관리자를 가질 수 있음 |
| Store | Table | 1:N | 한 매장은 여러 테이블을 가질 수 있음 |
| Store | MenuCategory | 1:N | 한 매장은 여러 카테고리를 가질 수 있음 |
| Table | TableSession | 1:N | 한 테이블은 여러 세션을 가질 수 있음 |
| TableSession | Order | 1:N | 한 세션은 여러 주문을 가질 수 있음 |
| MenuCategory | MenuItem | 1:N | 한 카테고리는 여러 메뉴를 가질 수 있음 |
| Order | OrderItem | 1:N | 한 주문은 여러 주문 아이템을 가질 수 있음 |
| MenuItem | OrderItem | 1:N | 한 메뉴는 여러 주문 아이템에 포함될 수 있음 |
| Store | OrderHistory | 1:N | 한 매장은 여러 주문 이력을 가질 수 있음 |
| Table | OrderHistory | 1:N | 한 테이블은 여러 주문 이력을 가질 수 있음 |
| TableSession | OrderHistory | 1:N | 한 세션은 여러 주문 이력을 가질 수 있음 |
| Order | OrderHistory | 1:N | 한 주문은 여러 이력 레코드를 가질 수 있음 |

---

## 데이터 타입 정의

### UUID
- 128-bit 고유 식별자
- 형식: `550e8400-e29b-41d4-a716-446655440000`
- 생성: UUID v4 사용

### Decimal(10, 2)
- 정밀도: 10자리
- 소수점: 2자리
- 예: `12345.67`

### Timestamp
- ISO 8601 형식: `2026-02-09T12:34:56Z`
- UTC 기준

### Enum (주문 상태)
- `대기중` (PENDING)
- `준비중` (PREPARING)
- `완료` (COMPLETED)

---

## 인덱스 전략

### 성능 최적화를 위한 인덱스

**Store**:
- `store_identifier` (Unique Index)

**Admin**:
- `(store_id, username)` (Composite Unique Index)

**Table**:
- `(store_id, table_number)` (Composite Unique Index)

**TableSession**:
- `table_id` (Index)
- `(table_id, is_active)` (Composite Index - 활성 세션 조회)

**MenuCategory**:
- `(store_id, display_order)` (Composite Index)

**MenuItem**:
- `(store_id, category_id, display_order)` (Composite Index)
- `is_available` (Index - 품절 필터링)

**Order**:
- `(store_id, order_number)` (Composite Unique Index)
- `(session_id, created_at)` (Composite Index - 세션별 주문 조회)
- `status` (Index - 상태별 필터링)

**OrderItem**:
- `order_id` (Index)
- `menu_id` (Index)

**OrderHistory**:
- `(store_id, table_id, session_completed_at)` (Composite Index)
- `session_id` (Index)

---

## 제약 조건 요약

### Unique Constraints
- Store: `store_identifier`
- Admin: `(store_id, username)`
- Table: `(store_id, table_number)`
- MenuCategory: `(store_id, name)`
- Order: `(store_id, order_number)`

### Check Constraints
- MenuItem: `price > 0`
- MenuItem: `display_order >= 0`
- MenuCategory: `display_order >= 0`
- OrderItem: `quantity > 0`
- OrderItem: `subtotal = price_snapshot * quantity`
- Order: `total_amount >= 0`
- TableSession: `session_end_time > session_start_time` (if not null)

### Foreign Key Constraints
- 모든 FK는 CASCADE DELETE 또는 RESTRICT 정책 적용
- OrderItem → MenuItem: RESTRICT (메뉴 삭제 시 주문 아이템 유지)
- OrderItem → Order: CASCADE (주문 삭제 시 주문 아이템도 삭제)

---

## 데이터 무결성 규칙

### 1. 활성 세션 제약
- 한 테이블은 동시에 하나의 활성 세션만 가질 수 있음
- `is_active = true`인 TableSession은 테이블당 최대 1개

### 2. 주문 번호 생성 규칙
- 형식: `YYYYMMDD-NNN`
- 예: `20260209-001`, `20260209-002`
- 날짜별로 순차 번호 증가

### 3. 스냅샷 데이터 보존
- OrderItem의 `menu_name_snapshot`, `price_snapshot`은 주문 시점 데이터 저장
- 메뉴 가격 변경 또는 삭제 시에도 기존 주문 데이터 유지

### 4. 세션 종료 시 이력 이동
- 세션 종료 시 해당 세션의 모든 주문이 OrderHistory로 복사
- 원본 Order는 유지되지만 고객 화면에서는 표시되지 않음

---

## 확장 가능성

### 향후 확장 가능한 필드

**MenuItem**:
- `allergen_info`: Text - 알레르기 정보
- `nutrition_info`: JSON - 영양 정보
- `tags`: Array - 태그 (인기, 신메뉴 등)

**Order**:
- `payment_method`: Enum - 결제 방법 (향후 결제 기능 추가 시)
- `payment_status`: Enum - 결제 상태

**TableSession**:
- `customer_count`: Integer - 고객 수
- `notes`: Text - 특이사항

---

## 결론

9개의 도메인 엔티티가 정의되었으며, 각 엔티티는 명확한 책임과 관계를 가지고 있습니다. 데이터 무결성을 위한 제약 조건과 성능 최적화를 위한 인덱스 전략이 포함되어 있습니다.

**다음 단계**: Business Logic Model 설계 (비즈니스 프로세스, 흐름도, 상태 전이)
