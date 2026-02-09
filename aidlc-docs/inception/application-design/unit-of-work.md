# Unit of Work Definition

## 개요

테이블오더 서비스는 **Single Unit** 전략으로 구현됩니다. 전체 시스템(Frontend + Backend + Database)을 하나의 통합된 작업 단위로 개발합니다.

**분해 전략**: Monolithic Architecture에 맞춰 단일 Unit으로 구성하되, 내부적으로 명확한 레이어 분리를 유지합니다.

---

## Unit 목록

### Unit 1: Table Order Service (전체 시스템)

**Unit ID**: `table-order-service`

**Unit 이름**: Table Order Service

**Unit 타입**: Monolithic Application

**책임**:
- 고객용 주문 인터페이스 제공
- 관리자용 관리 인터페이스 제공
- Backend API 및 비즈니스 로직 처리
- 데이터 저장 및 관리
- 실시간 통신 (SSE) 제공

**범위**:
- **Frontend**: Customer UI + Admin UI (Single Page Application)
- **Backend**: Customer API + Admin API + Service Layer
- **Database**: PostgreSQL/MySQL 전체 스키마
- **External Services**: Cloud Storage, SSE

**포함 컴포넌트** (Application Design 참조):
1. **Frontend Layer**:
   - Customer UI Component
   - Admin UI Component

2. **API Layer**:
   - Customer API Component
   - Admin API Component

3. **Business Logic Layer**:
   - Auth Service
   - Order Service
   - Menu Service
   - Table Service
   - SSE Service
   - Storage Service

4. **Data Access Layer**:
   - Database Access Component

5. **External Services**:
   - Database (PostgreSQL/MySQL)
   - Cloud Storage (S3/Cloud Storage)

**포함 User Stories**: 26개 전체 Stories (Epic 1-4 모두 포함)

**예상 개발 기간**: 12-18일

**우선순위**: High (MVP 전체)

---

## Unit 상세 정의

### 1. Frontend 구현

#### 1.1 Customer UI
**책임**:
- 테이블 자동 로그인 및 세션 관리
- 메뉴 조회 및 탐색
- 장바구니 관리
- 주문 생성 및 내역 조회

**주요 화면**:
- 메뉴 화면 (기본 화면)
- 장바구니 화면
- 주문 내역 화면
- 주문 확인 화면

**기술 스택**: React/Vue/Angular (SPA)

**구현 우선순위**: 1순위 (Customer UI First)

---

#### 1.2 Admin UI
**책임**:
- 관리자 로그인 및 인증
- 실시간 주문 모니터링 (SSE)
- 테이블 관리 (초기 설정, 세션 종료, 과거 내역)
- 메뉴 관리 (CRUD)

**주요 화면**:
- 로그인 화면
- 주문 대시보드 (그리드 레이아웃)
- 테이블 관리 화면
- 메뉴 관리 화면

**기술 스택**: React/Vue/Angular (SPA)

**구현 우선순위**: 2순위 (Customer UI 이후)

---

### 2. Backend 구현

#### 2.1 Customer API
**책임**:
- 테이블 인증 API
- 메뉴 조회 API
- 주문 생성 및 조회 API

**주요 엔드포인트**:
- `POST /api/customer/auth/login`
- `POST /api/customer/auth/refresh`
- `GET /api/customer/menus`
- `GET /api/customer/menus/:id`
- `POST /api/customer/orders`
- `GET /api/customer/orders`
- `GET /api/customer/orders/:id`

**구현 우선순위**: 1순위 (Customer API First)

---

#### 2.2 Admin API
**책임**:
- 관리자 인증 API
- 주문 모니터링 및 관리 API
- 테이블 관리 API
- 메뉴 관리 API
- SSE 실시간 통신 API

**주요 엔드포인트**:
- `POST /api/admin/auth/login`
- `POST /api/admin/auth/refresh`
- `GET /api/admin/orders`
- `GET /api/admin/orders/stream` (SSE)
- `PATCH /api/admin/orders/:id/status`
- `DELETE /api/admin/orders/:id`
- `GET /api/admin/tables`
- `POST /api/admin/tables`
- `PATCH /api/admin/tables/:id`
- `POST /api/admin/tables/:id/complete-session`
- `GET /api/admin/tables/:id/history`
- `GET /api/admin/menus`
- `POST /api/admin/menus`
- `PATCH /api/admin/menus/:id`
- `DELETE /api/admin/menus/:id`
- `PATCH /api/admin/menus/reorder`

**구현 우선순위**: 2순위 (Customer API 이후)

---

#### 2.3 Service Layer
**책임**:
- 비즈니스 로직 처리
- 트랜잭션 관리
- 외부 서비스 통합

**Service 목록 및 구현 순서** (Sequential):
1. **Auth Service** (1순위)
   - JWT 토큰 생성/검증
   - 비밀번호 해싱/검증
   - 테이블 및 관리자 인증

2. **Menu Service** (2순위)
   - 메뉴 CRUD
   - 카테고리 관리
   - 메뉴 순서 관리

3. **Storage Service** (3순위)
   - 이미지 업로드/삭제
   - Cloud Storage 통합

4. **Table Service** (4순위)
   - 테이블 생성/설정
   - 세션 라이프사이클 관리
   - 과거 내역 관리

5. **Order Service** (5순위)
   - 주문 생성/조회
   - 주문 상태 관리
   - 주문 삭제

6. **SSE Service** (6순위)
   - SSE 연결 관리
   - 실시간 이벤트 브로드캐스트

**구현 전략**: 의존성 순서대로 순차 구현

---

### 3. Database 구현

**구현 전략**: All at Once (전체 스키마 한 번에 구현)

**테이블 목록**:
1. **Store** - 매장 정보
2. **Admin** - 관리자 정보
3. **Table** - 테이블 정보
4. **TableSession** - 테이블 세션
5. **MenuCategory** - 메뉴 카테고리
6. **MenuItem** - 메뉴 아이템
7. **Order** - 주문
8. **OrderItem** - 주문 아이템
9. **OrderHistory** - 주문 이력

**기술 스택**: PostgreSQL 또는 MySQL

**마이그레이션**: 초기 스키마 생성 스크립트 제공

---

### 4. 실시간 통신 (SSE)

**구현 시점**: Early (초기 단계에서 SSE 인프라 구축)

**책임**:
- Admin UI와 Backend 간 실시간 통신
- 신규 주문 이벤트 전송
- 주문 상태 변경 이벤트 전송

**이벤트 타입**:
- `new_order`: 신규 주문 생성
- `status_change`: 주문 상태 변경
- `order_deleted`: 주문 삭제

---

## 코드 구조 (Greenfield)

### 디렉토리 구조

**전략**: Layer-based (레이어별로 디렉토리 분리)

```
table-order-service/
├── frontend/                      # Frontend 애플리케이션
│   ├── src/
│   │   ├── components/           # 공통 컴포넌트
│   │   ├── pages/                # 페이지 컴포넌트
│   │   │   ├── customer/         # 고객용 페이지
│   │   │   │   ├── MenuPage.jsx
│   │   │   │   ├── CartPage.jsx
│   │   │   │   └── OrderHistoryPage.jsx
│   │   │   └── admin/            # 관리자용 페이지
│   │   │       ├── LoginPage.jsx
│   │   │       ├── DashboardPage.jsx
│   │   │       ├── TableManagementPage.jsx
│   │   │       └── MenuManagementPage.jsx
│   │   ├── services/             # API 호출 서비스
│   │   │   ├── customerApi.js
│   │   │   └── adminApi.js
│   │   ├── utils/                # 유틸리티 함수
│   │   ├── App.jsx               # 메인 앱
│   │   └── index.jsx             # 엔트리 포인트
│   ├── public/                   # 정적 파일
│   └── package.json
│
├── backend/                       # Backend 애플리케이션
│   ├── api/                      # API Layer
│   │   ├── customer/             # 고객용 API
│   │   │   ├── auth.py
│   │   │   ├── menu.py
│   │   │   └── order.py
│   │   └── admin/                # 관리자용 API
│   │       ├── auth.py
│   │       ├── order.py
│   │       ├── table.py
│   │       ├── menu.py
│   │       └── sse.py
│   │
│   ├── services/                 # Service Layer
│   │   ├── auth_service.py
│   │   ├── order_service.py
│   │   ├── menu_service.py
│   │   ├── table_service.py
│   │   ├── sse_service.py
│   │   └── storage_service.py
│   │
│   ├── models/                   # Data Models
│   │   ├── store.py
│   │   ├── admin.py
│   │   ├── table.py
│   │   ├── menu.py
│   │   └── order.py
│   │
│   ├── utils/                    # 유틸리티 함수
│   │   ├── jwt_utils.py
│   │   ├── password_utils.py
│   │   └── validators.py
│   │
│   ├── config/                   # 설정 파일
│   │   ├── database.py
│   │   ├── storage.py
│   │   └── settings.py
│   │
│   ├── migrations/               # 데이터베이스 마이그레이션
│   │   └── init_schema.sql
│   │
│   ├── tests/                    # 테스트 코드
│   │   ├── test_api/
│   │   ├── test_services/
│   │   └── test_models/
│   │
│   ├── main.py                   # 애플리케이션 엔트리 포인트
│   └── requirements.txt          # Python 의존성
│
├── docs/                          # 문서 (aidlc-docs 제외)
│   ├── api/                      # API 문서
│   └── deployment/               # 배포 문서
│
├── docker/                        # Docker 설정 (선택사항)
│   ├── Dockerfile.frontend
│   ├── Dockerfile.backend
│   └── docker-compose.yml
│
├── .env.example                   # 환경 변수 예시
├── .gitignore
└── README.md
```

---

### 파일 명명 규칙

**Python (Backend)**:
- 파일명: `snake_case.py` (예: `auth_service.py`)
- 클래스명: `PascalCase` (예: `AuthService`)
- 함수명: `snake_case` (예: `create_order`)
- 상수: `UPPER_SNAKE_CASE` (예: `MAX_SESSION_TIME`)

**JavaScript/TypeScript (Frontend)**:
- 파일명: `PascalCase.jsx` (컴포넌트), `camelCase.js` (유틸리티)
- 컴포넌트명: `PascalCase` (예: `MenuPage`)
- 함수명: `camelCase` (예: `loadMenus`)
- 상수: `UPPER_SNAKE_CASE` (예: `API_BASE_URL`)

---

### 모듈 구조

**Backend 모듈**:
- `api`: API 엔드포인트 정의 (Flask/Django views)
- `services`: 비즈니스 로직 (Service Layer)
- `models`: 데이터 모델 (ORM models)
- `utils`: 공통 유틸리티 함수
- `config`: 설정 및 환경 변수

**Frontend 모듈**:
- `components`: 재사용 가능한 UI 컴포넌트
- `pages`: 페이지 레벨 컴포넌트
- `services`: API 호출 로직
- `utils`: 공통 유틸리티 함수

---

## 배포 모델

**전략**: Single Deployment (Frontend와 Backend를 하나의 배포 단위로)

**배포 옵션**:
1. **Static + API Server**: Frontend를 정적 파일로 빌드하고 Backend API 서버와 함께 배포
2. **Containerized**: Docker 컨테이너로 Frontend와 Backend를 함께 패키징
3. **Cloud Platform**: AWS/Azure/GCP의 App Service 또는 Elastic Beanstalk 사용

**배포 구성**:
- Frontend: 빌드된 정적 파일 (HTML, CSS, JS)
- Backend: Python 애플리케이션 서버 (Gunicorn, uWSGI 등)
- Database: 관리형 데이터베이스 서비스 (RDS, Cloud SQL 등)
- Storage: Cloud Storage (S3, Cloud Storage 등)

---

## 테스트 전략

**전략**: Per Unit (Unit 완성 후 해당 Unit 테스트 작성)

**테스트 레벨**:
1. **Unit Test**: 각 Service 메서드 단위 테스트
2. **Integration Test**: API 엔드포인트 통합 테스트
3. **E2E Test**: 전체 사용자 시나리오 테스트

**테스트 도구**:
- Backend: pytest, unittest
- Frontend: Jest, React Testing Library
- E2E: Cypress, Selenium

**테스트 커버리지 목표**: 80% 이상

---

## 구현 순서

### Phase 1: 기반 구조 (1-2일)
1. 프로젝트 초기 설정
2. 디렉토리 구조 생성
3. Database 스키마 생성
4. 기본 설정 파일 작성

### Phase 2: 고객 기능 (4-6일)
1. Auth Service 구현 (테이블 인증)
2. Menu Service 구현
3. Storage Service 구현
4. Customer API 구현
5. Customer UI 구현
6. 고객 기능 테스트

### Phase 3: 주문 기능 (3-4일)
1. Table Service 구현
2. Order Service 구현
3. 주문 API 추가
4. 주문 UI 추가
5. 주문 기능 테스트

### Phase 4: 관리자 기능 (4-6일)
1. Admin API 구현
2. SSE Service 구현
3. Admin UI 구현
4. 관리자 기능 테스트

### Phase 5: 통합 및 배포 (2-3일)
1. 전체 통합 테스트
2. E2E 테스트
3. 성능 테스트
4. 배포 준비

**총 예상 기간**: 14-21일

---

## 성공 기준

### 기능 완성도
- [ ] 모든 26개 User Stories의 Acceptance Criteria 충족
- [ ] 고객용 5개 기능 완성
- [ ] 관리자용 4개 기능 완성

### 성능
- [ ] API 응답 시간 < 500ms (95 percentile)
- [ ] SSE 업데이트 < 2초
- [ ] 동시 사용자 50명 지원

### 보안
- [ ] JWT 인증 구현
- [ ] bcrypt 비밀번호 해싱
- [ ] HTTPS 통신

### 테스트
- [ ] Unit Test 커버리지 80% 이상
- [ ] Integration Test 통과
- [ ] E2E Test 통과

### 문서화
- [ ] API 문서 (OpenAPI/Swagger)
- [ ] 빌드 및 테스트 지침
- [ ] 배포 가이드

---

## 리스크 및 완화 전략

### 리스크 1: SSE 구현 복잡도
**완화 전략**: 초기 단계에서 SSE 인프라를 구축하고 충분한 테스트 수행

### 리스크 2: 세션 관리 복잡도
**완화 전략**: Table Service에서 세션 라이프사이클을 명확히 정의하고 트랜잭션 관리 철저히 수행

### 리스크 3: 실시간 동기화 이슈
**완화 전략**: SSE 이벤트 큐 관리 및 재연결 메커니즘 구현

### 리스크 4: 통합 테스트 복잡도
**완화 전략**: 각 기능 완성 시마다 통합 테스트 수행하여 조기 발견

---

## 요약

**Unit 수**: 1개 (Table Order Service)

**Unit 타입**: Monolithic Application

**주요 특징**:
- Single Unit 전략으로 전체 시스템 통합 개발
- Layer-based 코드 구조로 명확한 레이어 분리
- Customer First 우선순위로 고객 기능부터 구현
- Sequential Service 구현으로 의존성 관리
- Single Deployment로 배포 단순화

**다음 단계**: Unit 간 의존성 분석 (단일 Unit이므로 외부 의존성만 분석)
