# Business Logic Model - Table Order Service

## 개요

Table Order Service의 주요 비즈니스 프로세스, 데이터 흐름, 상태 전이를 정의합니다.

**설계 원칙**:
- 명확한 비즈니스 프로세스 정의
- 데이터 흐름 가시화
- 상태 전이 규칙 명시
- 에러 처리 시나리오 포함

---

## 주요 비즈니스 프로세스

### 1. 테이블 초기 설정 프로세스

**목적**: 관리자가 테이블을 초기 설정하고 세션을 시작

**액터**: 관리자

**프로세스 흐름**:
```
[관리자] → [테이블 설정 화면]
    ↓
[테이블 번호 입력] (숫자만)
    ↓
[비밀번호 입력]
    ↓
[설정 저장 요청] → [Admin API]
    ↓
[비밀번호 해싱] (bcrypt 10 rounds)
    ↓
[Table 레코드 생성/업데이트]
    ↓
[TableSession 생성] (is_active = true)
    ↓
[16시간 세션 시작]
    ↓
[성공 응답] → [관리자 화면]
```

**입력**:
- `store_id`: 매장 ID
- `table_number`: 테이블 번호 (숫자만)
- `password`: 비밀번호 (평문)

**출력**:
- `table_id`: 생성된 테이블 ID
- `session_id`: 생성된 세션 ID
- `session_start_time`: 세션 시작 시각

**비즈니스 규칙**:
- 테이블 번호는 매장 내에서 고유해야 함
- 비밀번호는 bcrypt로 해싱 (최소 10 rounds)
- 세션은 16시간 동안 유효
- 한 테이블은 동시에 하나의 활성 세션만 가질 수 있음

**에러 시나리오**:
- 중복된 테이블 번호: 400 Bad Request
- 비밀번호 해싱 실패: 500 Internal Server Error
- 데이터베이스 저장 실패: 500 Internal Server Error

---

### 2. 고객 자동 로그인 프로세스

**목적**: 고객이 테이블에서 자동으로 로그인

**액터**: 고객

**프로세스 흐름**:
```
[고객] → [Customer UI 접속]
    ↓
[Browser Cookies 확인]
    ↓
[Cookies 존재?]
    ├─ Yes → [JWT 토큰 검증]
    │           ↓
    │       [토큰 유효?]
    │           ├─ Yes → [메뉴 화면 표시]
    │           └─ No → [로그인 화면 표시]
    │
    └─ No → [로그인 화면 표시]
            ↓
        [매장 식별자, 테이블 번호, 비밀번호 입력]
            ↓
        [로그인 요청] → [Customer API]
            ↓
        [테이블 정보 검증]
            ↓
        [비밀번호 검증] (bcrypt)
            ↓
        [JWT 토큰 생성] (16시간 만료)
            ↓
        [Cookies에 토큰 저장]
            ↓
        [메뉴 화면 표시]
```

**입력**:
- `store_identifier`: 매장 식별자
- `table_number`: 테이블 번호
- `password`: 비밀번호 (평문)

**출력**:
- `token`: JWT 토큰
- `session_id`: 세션 ID
- `expires_in`: 만료 시간 (16시간)

**비즈니스 규칙**:
- JWT 토큰은 16시간 동안 유효
- 토큰은 Browser Cookies에 저장
- 페이지 새로고침 시 자동 로그인
- 16시간 후 자동 로그아웃

**에러 시나리오**:
- 잘못된 테이블 번호: 401 Unauthorized
- 잘못된 비밀번호: 401 Unauthorized
- 활성 세션 없음: 403 Forbidden
- 토큰 생성 실패: 500 Internal Server Error

---

### 3. 메뉴 조회 프로세스

**목적**: 고객이 메뉴를 조회하고 탐색

**액터**: 고객

**프로세스 흐름**:
```
[고객] → [메뉴 화면]
    ↓
[메뉴 목록 요청] → [Customer API]
    ↓
[JWT 토큰 검증]
    ↓
[매장 ID 추출]
    ↓
[MenuCategory 조회] (display_order 순)
    ↓
[MenuItem 조회] (category별, display_order 순)
    ↓
[품절 메뉴 필터링] (is_available = true)
    ↓
[메뉴 목록 반환]
    ↓
[카테고리별 메뉴 표시]
    ↓
[고객이 카테고리 선택]
    ↓
[선택된 카테고리 메뉴만 표시]
    ↓
[메뉴 카드 클릭]
    ↓
[메뉴 상세 정보 모달 표시]
```

**입력**:
- `store_id`: 매장 ID (JWT에서 추출)
- `category_id`: 카테고리 ID (선택사항)

**출력**:
- `categories`: 카테고리 목록
- `menus`: 메뉴 목록 (카테고리별)

**비즈니스 규칙**:
- 메뉴는 카테고리별로 분류
- 카테고리는 display_order 순으로 정렬
- 메뉴는 display_order 순으로 정렬
- 품절 메뉴는 표시하지 않음 (is_available = false)

**에러 시나리오**:
- 토큰 없음: 401 Unauthorized
- 토큰 만료: 401 Unauthorized
- 매장 정보 없음: 404 Not Found

---

### 4. 장바구니 관리 프로세스

**목적**: 고객이 장바구니에 메뉴를 추가/수정/삭제

**액터**: 고객

**프로세스 흐름**:
```
[고객] → [메뉴 상세 화면]
    ↓
[장바구니에 추가 버튼 클릭]
    ↓
[수량 선택] (기본값: 1)
    ↓
[장바구니에 추가]
    ↓
[Browser Cookies에 저장]
    ↓
[총 금액 계산]
    ↓
[장바구니 아이콘 업데이트] (아이템 수 표시)
    ↓
[장바구니 화면 이동]
    ↓
[장바구니 아이템 목록 표시]
    ↓
[수량 변경 또는 삭제]
    ↓
[Cookies 업데이트]
    ↓
[총 금액 재계산]
```

**데이터 구조 (Browser Cookies)**:
```json
{
  "cart": [
    {
      "menu_id": "uuid",
      "menu_name": "아메리카노",
      "price": 4500,
      "quantity": 2
    },
    {
      "menu_id": "uuid",
      "menu_name": "카페라떼",
      "price": 5000,
      "quantity": 1
    }
  ],
  "total_amount": 14000,
  "expires_at": "2026-02-09T12:34:56Z"
}
```

**비즈니스 규칙**:
- 장바구니는 Browser Cookies에 저장
- 페이지 새로고침 후에도 장바구니 유지
- 장바구니는 30분 후 자동 만료 (시간 기반)
- 수량 제한 없음
- 총 금액은 실시간 계산

**에러 시나리오**:
- Cookies 저장 실패: 로컬 스토리지 사용
- 장바구니 만료: 빈 장바구니로 초기화

---

### 5. 주문 생성 프로세스

**목적**: 고객이 장바구니 내용을 주문으로 전환

**액터**: 고객

**프로세스 흐름**:
```
[고객] → [장바구니 화면]
    ↓
[주문하기 버튼 클릭]
    ↓
[주문 확인 화면 표시]
    ↓
[최종 확인 버튼 클릭]
    ↓
[주문 생성 요청] → [Customer API]
    ↓
[JWT 토큰 검증]
    ↓
[세션 ID 추출]
    ↓
[트랜잭션 시작]
    ↓
[메뉴 재고 확인] (is_available = true)
    ↓
[주문 번호 생성] (YYYYMMDD-NNN)
    ↓
[Order 레코드 생성]
    │   - status: 대기중
    │   - total_amount: 계산
    ↓
[OrderItem 레코드 생성] (각 메뉴별)
    │   - menu_name_snapshot: 현재 메뉴명
    │   - price_snapshot: 현재 가격
    │   - quantity: 수량
    │   - subtotal: price * quantity
    ↓
[비관적 잠금 적용] (동시성 제어)
    ↓
[트랜잭션 커밋]
    ↓
[SSE 이벤트 발생] (new_order)
    ↓
[성공 응답] → [고객 화면]
    ↓
[주문 번호 5초간 표시]
    ↓
[장바구니 비우기]
    ↓
[메뉴 화면으로 리다이렉트]
```

**입력**:
- `session_id`: 세션 ID (JWT에서 추출)
- `items`: 주문 아이템 목록
  - `menu_id`: 메뉴 ID
  - `quantity`: 수량

**출력**:
- `order_id`: 주문 ID
- `order_number`: 주문 번호
- `total_amount`: 총 금액

**비즈니스 규칙**:
- 주문 번호는 날짜 기반 (YYYYMMDD-NNN)
- 메뉴 재고 확인 (품절 여부만)
- 비관적 잠금으로 동시성 제어
- 주문 시점 가격을 스냅샷으로 저장
- 주문 성공 시 SSE 이벤트 발생
- 주문 성공 후 장바구니 자동 비우기

**에러 시나리오**:
- 품절 메뉴 포함: 400 Bad Request (롤백 + 알림)
- 동시성 충돌: 409 Conflict (롤백 + 재시도 안내)
- 트랜잭션 실패: 500 Internal Server Error (롤백 + 알림)
- 주문 실패 시 장바구니 유지

---

### 6. 주문 상태 변경 프로세스

**목적**: 관리자가 주문 상태를 변경

**액터**: 관리자

**프로세스 흐름**:
```
[관리자] → [주문 대시보드]
    ↓
[주문 카드 선택]
    ↓
[상태 변경 버튼 클릭]
    ↓
[새로운 상태 선택] (대기중/준비중/완료)
    ↓
[상태 변경 요청] → [Admin API]
    ↓
[JWT 토큰 검증]
    ↓
[주문 조회]
    ↓
[상태 전이 규칙 검증]
    │   - 대기중 → 준비중 (허용)
    │   - 준비중 → 완료 (허용)
    │   - 대기중 → 완료 (불허)
    │   - 역방향 전이 (불허)
    ↓
[Order.status 업데이트]
    ↓
[SSE 이벤트 발생] (status_change)
    ↓
[성공 응답] → [관리자 화면]
    ↓
[주문 카드 상태 업데이트]
```

**입력**:
- `order_id`: 주문 ID
- `new_status`: 새로운 상태 (대기중/준비중/완료)

**출력**:
- `order`: 업데이트된 주문 정보

**비즈니스 규칙**:
- 상태 전이는 선형만 허용
- 관리자만 상태 변경 가능
- 상태 변경 시 SSE 이벤트 발생

**에러 시나리오**:
- 잘못된 상태 전이: 400 Bad Request
- 주문 없음: 404 Not Found
- 권한 없음: 403 Forbidden

---

### 7. 테이블 세션 종료 프로세스

**목적**: 관리자가 테이블 이용을 완료하고 세션을 종료

**액터**: 관리자

**프로세스 흐름**:
```
[관리자] → [테이블 관리 화면]
    ↓
[테이블 선택]
    ↓
[이용 완료 버튼 클릭]
    ↓
[확인 팝업 표시]
    ↓
[확인 버튼 클릭]
    ↓
[세션 종료 요청] → [Admin API]
    ↓
[JWT 토큰 검증]
    ↓
[트랜잭션 시작]
    ↓
[활성 세션 조회] (is_active = true)
    ↓
[해당 세션의 모든 주문 조회]
    ↓
[각 주문을 OrderHistory로 복사]
    │   - order_id
    │   - order_number
    │   - total_amount
    │   - order_created_at
    │   - session_completed_at (현재 시각)
    ↓
[TableSession.is_active = false]
    ↓
[TableSession.session_end_time = 현재 시각]
    ↓
[트랜잭션 커밋]
    ↓
[성공 응답] → [관리자 화면]
    ↓
[테이블 현재 주문 목록 0으로 리셋]
    ↓
[총 주문액 0으로 리셋]
```

**입력**:
- `table_id`: 테이블 ID

**출력**:
- `success`: 성공 여부
- `session_id`: 종료된 세션 ID
- `orders_archived`: 아카이빙된 주문 수

**비즈니스 규칙**:
- 세션 종료 시 모든 주문이 OrderHistory로 이동
- 원본 Order는 유지되지만 고객 화면에서는 표시되지 않음
- 세션 종료 후 테이블은 새로운 세션 시작 가능

**에러 시나리오**:
- 활성 세션 없음: 404 Not Found
- 트랜잭션 실패: 500 Internal Server Error (롤백)

---

### 8. 실시간 주문 모니터링 프로세스 (SSE)

**목적**: 관리자가 실시간으로 주문을 모니터링

**액터**: 관리자

**프로세스 흐름**:
```
[관리자] → [주문 대시보드]
    ↓
[SSE 연결 생성] → [Admin API /orders/stream]
    ↓
[JWT 토큰 검증]
    ↓
[매장 ID 추출]
    ↓
[SSE 연결 등록] (client_id, store_id)
    ↓
[연결 유지] (Keep-Alive)
    ↓
[이벤트 대기]
    ↓
[신규 주문 생성 시]
    ↓
[SSE 이벤트 발생] (new_order)
    │   - event: new_order
    │   - data: { order_id, table_id, order_number, total_amount }
    ↓
[관리자 화면에 신규 주문 표시]
    │   - 시각적 강조 (색상, 애니메이션)
    │   - 2초 이내 표시
    ↓
[주문 상태 변경 시]
    ↓
[SSE 이벤트 발생] (status_change)
    │   - event: status_change
    │   - data: { order_id, new_status }
    ↓
[관리자 화면에 상태 업데이트]
    ↓
[연결 끊김 시]
    ↓
[자동 재연결] (최대 3회 시도)
```

**SSE 이벤트 타입**:
1. **new_order**: 신규 주문 생성
2. **status_change**: 주문 상태 변경
3. **order_deleted**: 주문 삭제

**비즈니스 규칙**:
- SSE 연결은 매장별로 관리
- 신규 주문은 2초 이내에 표시
- 연결 끊김 시 자동 재연결
- 재연결 실패 시 폴링 방식으로 전환하지 않음 (사용자에게 재연결 안내)

**에러 시나리오**:
- 연결 실패: 재연결 시도 (최대 3회)
- 토큰 만료: 로그인 화면으로 리다이렉트
- 네트워크 에러: 재연결 안내 메시지 표시

---

### 9. 메뉴 관리 프로세스

**목적**: 관리자가 메뉴를 등록/수정/삭제

**액터**: 관리자

#### 9.1 메뉴 등록

**프로세스 흐름**:
```
[관리자] → [메뉴 관리 화면]
    ↓
[메뉴 등록 버튼 클릭]
    ↓
[메뉴 정보 입력]
    │   - 메뉴명
    │   - 가격 (양수만)
    │   - 설명
    │   - 카테고리
    │   - 이미지
    ↓
[등록 요청] → [Admin API]
    ↓
[JWT 토큰 검증]
    ↓
[입력 검증]
    │   - 필수 필드 확인
    │   - 가격 범위 확인 (> 0)
    ↓
[이미지 업로드] → [Cloud Storage]
    ↓
[이미지 URL 반환]
    ↓
[MenuItem 레코드 생성]
    │   - image_url: Cloud Storage URL
    │   - is_available: true (기본값)
    │   - display_order: 자동 할당 (마지막 순서 + 1)
    ↓
[성공 응답] → [관리자 화면]
    ↓
[메뉴 목록에 즉시 반영]
```

**이미지 업로드 실패 시**:
```
[이미지 업로드 실패]
    ↓
[기본 이미지 URL 사용]
    ↓
[MenuItem 레코드 생성]
    ↓
[성공 응답 (기본 이미지 사용 안내)]
```

#### 9.2 메뉴 수정

**프로세스 흐름**:
```
[관리자] → [메뉴 목록]
    ↓
[메뉴 선택]
    ↓
[수정 버튼 클릭]
    ↓
[메뉴 정보 수정]
    ↓
[저장 요청] → [Admin API]
    ↓
[JWT 토큰 검증]
    ↓
[입력 검증]
    ↓
[이미지 변경 시]
    │   - 기존 이미지 삭제 (Cloud Storage)
    │   - 새 이미지 업로드
    ↓
[MenuItem 레코드 업데이트]
    ↓
[성공 응답] → [관리자 화면]
    ↓
[메뉴 목록에 즉시 반영]
```

#### 9.3 메뉴 삭제

**프로세스 흐름**:
```
[관리자] → [메뉴 목록]
    ↓
[메뉴 선택]
    ↓
[삭제 버튼 클릭]
    ↓
[확인 팝업 표시]
    ↓
[확인 버튼 클릭]
    ↓
[삭제 요청] → [Admin API]
    ↓
[JWT 토큰 검증]
    ↓
[MenuItem 레코드 삭제]
    ↓
[이미지 삭제] (Cloud Storage)
    ↓
[성공 응답] → [관리자 화면]
    ↓
[메뉴 목록에서 제거]
```

**메뉴 삭제 시 기존 주문 처리**:
- 기존 주문의 OrderItem은 유지됨
- `menu_name_snapshot`으로 메뉴명 보존
- 고객은 과거 주문 내역에서 삭제된 메뉴명 확인 가능

---

## 상태 전이 다이어그램

### 주문 상태 전이

```
┌─────────┐
│ 대기중  │ (PENDING)
└────┬────┘
     │
     │ 관리자가 "준비중"으로 변경
     ↓
┌─────────┐
│ 준비중  │ (PREPARING)
└────┬────┘
     │
     │ 관리자가 "완료"로 변경
     ↓
┌─────────┐
│  완료   │ (COMPLETED)
└─────────┘
```

**허용되는 전이**:
- 대기중 → 준비중 ✅
- 준비중 → 완료 ✅

**허용되지 않는 전이**:
- 대기중 → 완료 ❌
- 준비중 → 대기중 ❌
- 완료 → 준비중 ❌
- 완료 → 대기중 ❌

---

### 테이블 세션 상태 전이

```
┌──────────────┐
│ 세션 없음    │
└──────┬───────┘
       │
       │ 관리자가 테이블 초기 설정
       ↓
┌──────────────┐
│ 활성 세션    │ (is_active = true)
│ (16시간)     │
└──────┬───────┘
       │
       │ 관리자가 "이용 완료" 처리
       ↓
┌──────────────┐
│ 종료된 세션  │ (is_active = false)
└──────┬───────┘
       │
       │ 관리자가 새로운 세션 시작
       ↓
┌──────────────┐
│ 활성 세션    │ (is_active = true)
└──────────────┘
```

---

## 데이터 흐름 다이어그램

### 주문 생성 데이터 흐름

```
[고객 Browser]
    │
    │ 1. 장바구니 데이터 (Cookies)
    ↓
[Customer API]
    │
    │ 2. JWT 토큰 검증
    ↓
[Auth Service]
    │
    │ 3. 세션 ID 추출
    ↓
[Order Service]
    │
    │ 4. 메뉴 재고 확인
    ↓
[Menu Service]
    │
    │ 5. 주문 번호 생성
    ↓
[Database]
    │
    │ 6. Order + OrderItem 생성
    ↓
[SSE Service]
    │
    │ 7. new_order 이벤트 발생
    ↓
[Admin Browser]
    │
    │ 8. 실시간 주문 표시
    ↓
[주문 대시보드]
```

---

### 메뉴 이미지 업로드 데이터 흐름

```
[관리자 Browser]
    │
    │ 1. 메뉴 정보 + 이미지 파일
    ↓
[Admin API]
    │
    │ 2. JWT 토큰 검증
    ↓
[Auth Service]
    │
    │ 3. 이미지 검증
    ↓
[Storage Service]
    │
    │ 4. 이미지 업로드
    ↓
[Cloud Storage]
    │
    │ 5. 이미지 URL 반환
    ↓
[Menu Service]
    │
    │ 6. MenuItem 레코드 생성
    ↓
[Database]
    │
    │ 7. 성공 응답
    ↓
[관리자 Browser]
```

---

## 동시성 제어

### 주문 생성 시 동시성 제어

**문제**: 여러 고객이 동시에 주문할 때 주문 번호 중복 또는 데이터 불일치 발생 가능

**해결책**: 비관적 잠금 (Pessimistic Locking)

**구현**:
```python
# 트랜잭션 시작
with transaction.atomic():
    # 비관적 잠금 적용
    order = Order.objects.select_for_update().create(
        store_id=store_id,
        table_id=table_id,
        session_id=session_id,
        order_number=generate_order_number(),
        total_amount=total_amount,
        status='대기중'
    )
    
    # OrderItem 생성
    for item in items:
        OrderItem.objects.create(
            order_id=order.id,
            menu_id=item['menu_id'],
            menu_name_snapshot=item['menu_name'],
            price_snapshot=item['price'],
            quantity=item['quantity'],
            subtotal=item['price'] * item['quantity']
        )
    
    # 트랜잭션 커밋
```

---

### 메뉴 순서 변경 시 동시성 제어

**문제**: 여러 관리자가 동시에 메뉴 순서를 변경할 때 순서 충돌 발생 가능

**해결책**: 낙관적 잠금 (Optimistic Locking) 또는 순차 처리

**구현**:
```python
# 낙관적 잠금 (버전 관리)
menu = MenuItem.objects.get(id=menu_id)
if menu.version != expected_version:
    raise ConcurrencyError("Menu has been modified by another user")

menu.display_order = new_order
menu.version += 1
menu.save()
```

---

## 트랜잭션 관리

### 주문 생성 트랜잭션

**범위**:
- Order 레코드 생성
- OrderItem 레코드 생성 (여러 개)
- 메뉴 재고 확인

**롤백 조건**:
- 메뉴 품절
- 데이터베이스 저장 실패
- 동시성 충돌

---

### 세션 종료 트랜잭션

**범위**:
- TableSession 업데이트 (is_active = false)
- OrderHistory 레코드 생성 (여러 개)

**롤백 조건**:
- 데이터베이스 저장 실패
- OrderHistory 생성 실패

---

## 비즈니스 규칙 요약

### 주문 관련
1. 주문 번호는 날짜 기반 (YYYYMMDD-NNN)
2. 주문 시점 가격을 스냅샷으로 저장
3. 주문 상태는 선형 전이만 허용
4. 주문 생성 시 비관적 잠금 적용
5. 주문 실패 시 롤백 + 사용자 알림

### 세션 관련
1. 한 테이블은 동시에 하나의 활성 세션만 가능
2. 세션은 16시간 동안 유효
3. 세션 종료 시 모든 주문이 OrderHistory로 이동
4. 세션 종료 후 새로운 세션 시작 가능

### 메뉴 관련
1. 메뉴 가격은 양수만 허용
2. 메뉴 삭제 시 기존 주문은 유지
3. 이미지 업로드 실패 시 기본 이미지 사용
4. 메뉴 순서는 display_order로 관리

### 인증 관련
1. JWT 토큰은 16시간 동안 유효
2. 비밀번호는 bcrypt로 해싱 (최소 10 rounds)
3. 16시간 후 자동 로그아웃

---

## 성능 고려사항

### 데이터베이스 쿼리 최적화
- 인덱스 활용 (store_id, session_id, status 등)
- N+1 쿼리 방지 (JOIN 또는 prefetch 사용)
- 페이지네이션 또는 무한 스크롤

### 캐싱 전략
- 메뉴 데이터 캐싱 (Redis)
- 카테고리 데이터 캐싱
- 캐시 무효화 (메뉴 수정/삭제 시)

### SSE 성능
- 연결 풀 관리
- 이벤트 큐 관리
- 메모리 사용량 모니터링

---

## 결론

Table Order Service의 주요 비즈니스 프로세스, 데이터 흐름, 상태 전이가 정의되었습니다. 각 프로세스는 명확한 입력/출력과 에러 처리 시나리오를 포함하고 있으며, 동시성 제어 및 트랜잭션 관리 전략이 수립되었습니다.

**다음 단계**: Business Rules 정의 (검증 규칙, 제약 조건, 에러 처리)
