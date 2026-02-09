# Application Components

## 아키텍처 개요

**아키텍처 스타일**: Monolithic Architecture (단일 애플리케이션)
- Frontend와 Backend가 하나의 애플리케이션으로 통합
- 단일 배포 단위로 관리
- 소규모 매장 환경에 적합한 단순한 구조

---

## 컴포넌트 구조

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend Layer                          │
│  ┌──────────────────────┐  ┌──────────────────────┐        │
│  │  Customer UI         │  │  Admin UI            │        │
│  │  - Menu View         │  │  - Order Dashboard   │        │
│  │  - Cart View         │  │  - Table Management  │        │
│  │  - Order History     │  │  - Menu Management   │        │
│  └──────────────────────┘  └──────────────────────┘        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      API Layer                              │
│  ┌──────────────────────┐  ┌──────────────────────┐        │
│  │  Customer API        │  │  Admin API           │        │
│  │  - Auth Endpoints    │  │  - Auth Endpoints    │        │
│  │  - Menu Endpoints    │  │  - Order Endpoints   │        │
│  │  - Order Endpoints   │  │  - Table Endpoints   │        │
│  └──────────────────────┘  │  - Menu Endpoints    │        │
│                             │  - SSE Endpoint      │        │
│                             └──────────────────────┘        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   Business Logic Layer                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ Auth Service │  │ Order Service│  │ Menu Service │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │Table Service │  │ SSE Service  │  │Storage Service│    │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Data Access Layer                        │
│  ┌──────────────────────────────────────────────┐          │
│  │           Database Access                    │          │
│  │  - Direct SQL / ORM                          │          │
│  └──────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    External Services                        │
│  ┌──────────────────────┐  ┌──────────────────────┐        │
│  │  Database            │  │  Cloud Storage       │        │
│  │  (PostgreSQL/MySQL)  │  │  (S3/Cloud Storage)  │        │
│  └──────────────────────┘  └──────────────────────┘        │
└─────────────────────────────────────────────────────────────┘
```

---

## 컴포넌트 목록

### 1. Frontend Components

#### 1.1 Customer UI Component
**목적**: 고객용 사용자 인터페이스 제공

**책임**:
- 메뉴 조회 및 탐색 화면 제공
- 장바구니 관리 UI 제공
- 주문 생성 및 확인 UI 제공
- 주문 내역 조회 화면 제공
- 자동 로그인 상태 관리

**주요 기능**:
- Menu View: 카테고리별 메뉴 표시, 메뉴 상세 정보
- Cart View: 장바구니 추가/삭제/수량 조절, 총액 계산
- Order History View: 현재 세션 주문 내역 표시
- Auto-login: Browser Cookies 기반 자동 로그인

**기술 스택**: React/Vue/Angular (SPA)

---

#### 1.2 Admin UI Component
**목적**: 관리자용 사용자 인터페이스 제공

**책임**:
- 실시간 주문 모니터링 대시보드 제공
- 테이블 관리 UI 제공
- 메뉴 관리 UI 제공
- 관리자 인증 UI 제공

**주요 기능**:
- Order Dashboard: 테이블별 그리드 레이아웃, 실시간 주문 업데이트 (SSE)
- Table Management: 테이블 초기 설정, 세션 종료, 과거 내역 조회
- Menu Management: 메뉴 CRUD, 카테고리 관리, 순서 조정
- Admin Auth: 로그인, 세션 관리

**기술 스택**: React/Vue/Angular (SPA)

---

### 2. API Layer Components

#### 2.1 Customer API Component
**목적**: 고객용 API 엔드포인트 제공

**책임**:
- 고객 인증 API 제공
- 메뉴 조회 API 제공
- 주문 생성 및 조회 API 제공
- 요청 검증 및 에러 처리

**주요 엔드포인트**:
- `POST /api/customer/auth/login` - 테이블 로그인
- `POST /api/customer/auth/refresh` - 토큰 갱신
- `GET /api/customer/menus` - 메뉴 목록 조회
- `GET /api/customer/menus/:id` - 메뉴 상세 조회
- `POST /api/customer/orders` - 주문 생성
- `GET /api/customer/orders` - 주문 내역 조회
- `GET /api/customer/orders/:id` - 주문 상세 조회

**기술 스택**: Python (Django/Flask) REST API

---

#### 2.2 Admin API Component
**목적**: 관리자용 API 엔드포인트 제공

**책임**:
- 관리자 인증 API 제공
- 주문 모니터링 및 관리 API 제공
- 테이블 관리 API 제공
- 메뉴 관리 API 제공
- SSE 실시간 통신 엔드포인트 제공
- 요청 검증 및 에러 처리

**주요 엔드포인트**:
- `POST /api/admin/auth/login` - 관리자 로그인
- `POST /api/admin/auth/refresh` - 토큰 갱신
- `GET /api/admin/orders` - 전체 주문 목록 조회
- `GET /api/admin/orders/stream` - SSE 실시간 주문 스트림
- `PATCH /api/admin/orders/:id/status` - 주문 상태 변경
- `DELETE /api/admin/orders/:id` - 주문 삭제
- `GET /api/admin/tables` - 테이블 목록 조회
- `POST /api/admin/tables` - 테이블 생성
- `PATCH /api/admin/tables/:id` - 테이블 설정 수정
- `POST /api/admin/tables/:id/complete-session` - 테이블 세션 종료
- `GET /api/admin/tables/:id/history` - 과거 주문 내역 조회
- `GET /api/admin/menus` - 메뉴 목록 조회
- `POST /api/admin/menus` - 메뉴 등록
- `PATCH /api/admin/menus/:id` - 메뉴 수정
- `DELETE /api/admin/menus/:id` - 메뉴 삭제
- `PATCH /api/admin/menus/reorder` - 메뉴 순서 변경

**기술 스택**: Python (Django/Flask) REST API + SSE

---

### 3. Business Logic Layer Components

#### 3.1 Auth Service Component
**목적**: 인증 및 인가 로직 처리

**책임**:
- JWT 토큰 생성 및 검증
- 비밀번호 해싱 및 검증 (bcrypt)
- 세션 관리 (16시간 타임아웃)
- 테이블 자동 로그인 처리
- 관리자 로그인 처리

**주요 기능**:
- `generate_jwt_token()`: JWT 토큰 생성
- `verify_jwt_token()`: JWT 토큰 검증
- `hash_password()`: 비밀번호 bcrypt 해싱
- `verify_password()`: 비밀번호 검증
- `authenticate_table()`: 테이블 인증
- `authenticate_admin()`: 관리자 인증
- `refresh_token()`: 토큰 갱신

---

#### 3.2 Order Service Component
**목적**: 주문 관련 비즈니스 로직 처리

**책임**:
- 주문 생성 및 검증
- 주문 상태 관리 (대기중/준비중/완료)
- 주문 조회 및 필터링
- 주문 삭제 및 수정
- 주문 금액 계산

**주요 기능**:
- `create_order()`: 주문 생성
- `get_orders_by_session()`: 세션별 주문 조회
- `get_orders_by_table()`: 테이블별 주문 조회
- `update_order_status()`: 주문 상태 변경
- `delete_order()`: 주문 삭제
- `calculate_order_total()`: 주문 총액 계산
- `validate_order()`: 주문 데이터 검증

---

#### 3.3 Menu Service Component
**목적**: 메뉴 관련 비즈니스 로직 처리

**책임**:
- 메뉴 CRUD 작업
- 카테고리 관리
- 메뉴 노출 순서 관리
- 메뉴 데이터 검증

**주요 기능**:
- `get_menus()`: 메뉴 목록 조회
- `get_menu_by_id()`: 메뉴 상세 조회
- `create_menu()`: 메뉴 등록
- `update_menu()`: 메뉴 수정
- `delete_menu()`: 메뉴 삭제
- `reorder_menus()`: 메뉴 순서 변경
- `validate_menu()`: 메뉴 데이터 검증

---

#### 3.4 Table Service Component
**목적**: 테이블 및 세션 관련 비즈니스 로직 처리

**책임**:
- 테이블 생성 및 설정
- 테이블 세션 라이프사이클 관리
- 테이블별 주문 집계
- 과거 주문 내역 관리

**주요 기능**:
- `create_table()`: 테이블 생성
- `update_table()`: 테이블 설정 수정
- `start_session()`: 테이블 세션 시작
- `complete_session()`: 테이블 세션 종료 (이용 완료)
- `get_table_orders()`: 테이블 현재 주문 조회
- `get_table_history()`: 테이블 과거 내역 조회
- `calculate_table_total()`: 테이블 총 주문액 계산

---

#### 3.5 SSE Service Component
**목적**: Server-Sent Events 실시간 통신 처리

**책임**:
- SSE 연결 관리
- 실시간 주문 이벤트 브로드캐스트
- 클라이언트 연결 상태 추적
- 이벤트 큐 관리

**주요 기능**:
- `create_sse_connection()`: SSE 연결 생성
- `broadcast_order_event()`: 주문 이벤트 브로드캐스트
- `send_event_to_client()`: 특정 클라이언트에 이벤트 전송
- `close_connection()`: 연결 종료
- `manage_event_queue()`: 이벤트 큐 관리

---

#### 3.6 Storage Service Component
**목적**: 파일 저장소 통합 및 관리

**책임**:
- 이미지 파일 업로드
- 이미지 URL 생성
- 파일 삭제
- Cloud Storage SDK 통합

**주요 기능**:
- `upload_image()`: 이미지 업로드
- `get_image_url()`: 이미지 URL 조회
- `delete_image()`: 이미지 삭제
- `validate_image()`: 이미지 파일 검증

---

### 4. Data Access Layer Components

#### 4.1 Database Access Component
**목적**: 데이터베이스 접근 및 쿼리 실행

**책임**:
- SQL 쿼리 실행
- 트랜잭션 관리
- Connection pooling
- 데이터 매핑

**주요 기능**:
- 각 컴포넌트가 직접 데이터베이스에 접근 (Direct Database Access)
- ORM 또는 Raw SQL 사용
- Prepared Statements로 SQL Injection 방지

**기술 스택**: PostgreSQL/MySQL + Python DB Driver

---

### 5. External Services

#### 5.1 Database
**목적**: 데이터 영구 저장

**책임**:
- 매장, 테이블, 메뉴, 주문 데이터 저장
- 트랜잭션 지원
- 데이터 무결성 보장

**기술 스택**: PostgreSQL 또는 MySQL

---

#### 5.2 Cloud Storage
**목적**: 이미지 파일 저장

**책임**:
- 메뉴 이미지 저장
- 이미지 URL 제공
- 파일 접근 제어

**기술 스택**: AWS S3, Google Cloud Storage, Azure Blob Storage

---

## 컴포넌트 간 통신 패턴

### Frontend ↔ API Layer
- **프로토콜**: HTTPS REST API
- **인증**: JWT 토큰 (Authorization Header)
- **데이터 형식**: JSON
- **실시간 통신**: Server-Sent Events (SSE) - Admin UI만 해당

### API Layer ↔ Business Logic Layer
- **호출 방식**: 직접 함수 호출 (Monolithic 구조)
- **데이터 전달**: Python 객체

### Business Logic Layer ↔ Data Access Layer
- **호출 방식**: 직접 데이터베이스 접근
- **쿼리 방식**: ORM 또는 Raw SQL

### Business Logic Layer ↔ External Services
- **Database**: DB Driver를 통한 직접 연결
- **Cloud Storage**: SDK를 통한 직접 연결

---

## 에러 처리 전략

**중앙 집중식 에러 핸들러**:
- API Layer에서 모든 에러를 캐치하고 처리
- 일관된 에러 응답 형식 제공
- 에러 로깅 (중앙 집중식 로깅 시스템)

**에러 응답 형식**:
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "User-friendly error message",
    "details": "Technical details (optional)"
  }
}
```

---

## 로깅 및 모니터링

**로깅 전략**:
- 애플리케이션 코드에 통합된 로깅
- 중앙 집중식 로깅 시스템 (ELK, CloudWatch 등)
- 로그 레벨: DEBUG, INFO, WARNING, ERROR, CRITICAL

**모니터링 항목**:
- API 응답 시간
- 에러 발생 빈도
- SSE 연결 상태
- 데이터베이스 쿼리 성능

---

## 보안 고려사항

**인증/인가**:
- JWT 토큰 기반 인증
- 16시간 세션 타임아웃
- bcrypt 비밀번호 해싱 (최소 10 rounds)

**통신 보안**:
- 모든 통신 HTTPS 암호화
- CORS 설정

**입력 검증**:
- 서버 측 입력 검증
- SQL Injection 방지 (Prepared Statements)
- XSS 방지

---

## 확장성 고려사항

**수평 확장**:
- Stateless API 설계 (JWT 토큰 기반)
- Database Connection Pooling
- 메뉴 데이터 캐싱 (Redis 등)

**성능 최적화**:
- API 응답 시간 < 500ms
- SSE 업데이트 < 2초
- 데이터베이스 인덱싱

---

## 컴포넌트 요약

| 컴포넌트 | 레이어 | 주요 책임 | 기술 스택 |
|---------|--------|----------|----------|
| Customer UI | Frontend | 고객용 UI | React/Vue/Angular |
| Admin UI | Frontend | 관리자용 UI | React/Vue/Angular |
| Customer API | API | 고객용 API 엔드포인트 | Python (Django/Flask) |
| Admin API | API | 관리자용 API 엔드포인트 | Python (Django/Flask) |
| Auth Service | Business Logic | 인증/인가 | Python |
| Order Service | Business Logic | 주문 관리 | Python |
| Menu Service | Business Logic | 메뉴 관리 | Python |
| Table Service | Business Logic | 테이블/세션 관리 | Python |
| SSE Service | Business Logic | 실시간 통신 | Python |
| Storage Service | Business Logic | 파일 저장소 통합 | Python |
| Database Access | Data Access | 데이터베이스 접근 | PostgreSQL/MySQL |
| Database | External | 데이터 저장 | PostgreSQL/MySQL |
| Cloud Storage | External | 이미지 저장 | S3/Cloud Storage |

