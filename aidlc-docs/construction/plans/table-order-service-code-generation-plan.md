# Code Generation Plan - Table Order Service

## 개요

Table Order Service의 전체 코드를 생성합니다. Monolithic Architecture로 Frontend (React) + Backend (FastAPI) + Database (PostgreSQL)를 통합 개발합니다.

**개발 방식**: Standard (일반 방식)

**프로젝트 타입**: Greenfield (신규 프로젝트)

**코드 위치**: Workspace Root (aidlc-docs/ 제외)

---

## 프로젝트 구조

```
workspace-root/
├── backend/                       # Backend 애플리케이션
│   ├── app/
│   │   ├── api/                  # API Layer
│   │   │   ├── customer/
│   │   │   └── admin/
│   │   ├── services/             # Service Layer
│   │   ├── models/               # Data Models
│   │   ├── schemas/              # Pydantic Schemas
│   │   ├── middleware/           # Middleware
│   │   └── utils/                # Utilities
│   ├── config/                   # Configuration
│   ├── migrations/               # DB Migrations
│   ├── tests/                    # Tests
│   ├── main.py                   # Entry Point
│   └── requirements.txt
│
├── frontend/                      # Frontend 애플리케이션
│   ├── src/
│   │   ├── pages/
│   │   │   ├── customer/
│   │   │   └── admin/
│   │   ├── components/
│   │   ├── services/
│   │   ├── hooks/
│   │   └── utils/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── config/                        # Deployment Config
│   ├── nginx.conf
│   └── systemd/
│
├── scripts/                       # Deployment Scripts
│   ├── deploy.sh
│   └── setup-server.sh
│
├── .env.example
├── .gitignore
└── README.md
```

---

## 구현 단계

### Phase 1: 프로젝트 초기 설정
- [x] Step 1: 프로젝트 디렉토리 구조 생성
- [x] Step 2: Backend 기본 설정 파일 생성 (requirements.txt, main.py, config)
- [x] Step 3: Frontend 기본 설정 파일 생성 (package.json, vite.config.js)
- [x] Step 4: 환경 변수 예시 파일 생성 (.env.example)
- [x] Step 5: Git 설정 파일 생성 (.gitignore)
- [x] Step 6: README.md 생성

### Phase 2: Database Layer
- [ ] Step 7: Database Models 생성 (9개 엔티티)
- [ ] Step 8: Database 초기 마이그레이션 스크립트 생성 (Alembic)
- [ ] Step 9: Database 연결 설정 및 세션 관리

### Phase 3: Backend - Auth Service
- [ ] Step 10: Pydantic Schemas 생성 (Auth 관련)
- [ ] Step 11: Auth Service 구현 (JWT, 비밀번호 해싱)
- [ ] Step 12: Auth Middleware 구현
- [ ] Step 13: Customer Auth API 구현
- [ ] Step 14: Admin Auth API 구현
- [ ] Step 15: Auth Service Unit Tests

### Phase 4: Backend - Menu Service
- [ ] Step 16: Pydantic Schemas 생성 (Menu 관련)
- [ ] Step 17: Menu Service 구현
- [ ] Step 18: Customer Menu API 구현
- [ ] Step 19: Admin Menu API 구현
- [ ] Step 20: Menu Service Unit Tests

### Phase 5: Backend - Storage Service
- [ ] Step 21: Storage Service 구현 (S3 통합)
- [ ] Step 22: 이미지 업로드 API 구현
- [ ] Step 23: Storage Service Unit Tests

### Phase 6: Backend - Table Service
- [ ] Step 24: Pydantic Schemas 생성 (Table 관련)
- [ ] Step 25: Table Service 구현
- [ ] Step 26: Admin Table API 구현
- [ ] Step 27: Table Service Unit Tests

### Phase 7: Backend - Order Service
- [ ] Step 28: Pydantic Schemas 생성 (Order 관련)
- [ ] Step 29: Order Service 구현
- [ ] Step 30: Customer Order API 구현
- [ ] Step 31: Admin Order API 구현
- [ ] Step 32: Order Service Unit Tests

### Phase 8: Backend - SSE Service
- [ ] Step 33: SSE Service 구현
- [ ] Step 34: Admin SSE API 구현 (/api/admin/orders/stream)
- [ ] Step 35: SSE Service Unit Tests

### Phase 9: Backend - Middleware & Utils
- [ ] Step 36: Logging Middleware 구현
- [ ] Step 37: Error Handler Middleware 구현
- [ ] Step 38: CORS Middleware 설정
- [ ] Step 39: Request ID Middleware 구현
- [ ] Step 40: Utility 함수 구현 (validators, formatters)

### Phase 10: Frontend - Customer UI
- [ ] Step 41: Customer 공통 컴포넌트 생성
- [ ] Step 42: Customer API Service 구현 (Axios)
- [ ] Step 43: Customer Auth Hook 구현
- [ ] Step 44: Menu Page 구현
- [ ] Step 45: Cart Page 구현
- [ ] Step 46: Order History Page 구현
- [ ] Step 47: Customer UI Unit Tests

### Phase 11: Frontend - Admin UI
- [ ] Step 48: Admin 공통 컴포넌트 생성
- [ ] Step 49: Admin API Service 구현 (Axios + SSE)
- [ ] Step 50: Admin Auth Hook 구현
- [ ] Step 51: Login Page 구현
- [ ] Step 52: Dashboard Page 구현 (SSE 통합)
- [ ] Step 53: Table Management Page 구현
- [ ] Step 54: Menu Management Page 구현
- [ ] Step 55: Admin UI Unit Tests

### Phase 12: Integration & Configuration
- [ ] Step 56: Backend Integration Tests
- [ ] Step 57: Frontend Integration Tests
- [ ] Step 58: Nginx 설정 파일 생성
- [ ] Step 59: systemd 서비스 파일 생성
- [ ] Step 60: 배포 스크립트 생성 (deploy.sh, setup-server.sh)

### Phase 13: Documentation
- [ ] Step 61: API 문서 생성 (OpenAPI/Swagger)
- [ ] Step 62: 빌드 및 테스트 지침 생성
- [ ] Step 63: 배포 가이드 생성
- [ ] Step 64: 코드 요약 문서 생성 (aidlc-docs/construction/table-order-service/code/)

---

## User Stories 매핑

### Epic 1: 고객 주문 기능 (Customer Ordering)
- **Story 1.1**: 테이블 자동 로그인 → Step 13, 43, 44
- **Story 1.2**: 메뉴 조회 → Step 18, 44
- **Story 1.3**: 장바구니 관리 → Step 45
- **Story 1.4**: 주문 생성 → Step 30, 45
- **Story 1.5**: 주문 내역 조회 → Step 30, 46

### Epic 2: 관리자 주문 관리 (Admin Order Management)
- **Story 2.1**: 관리자 로그인 → Step 14, 51
- **Story 2.2**: 실시간 주문 모니터링 → Step 34, 52
- **Story 2.3**: 주문 상태 변경 → Step 31, 52
- **Story 2.4**: 주문 삭제 → Step 31, 52

### Epic 3: 테이블 관리 (Table Management)
- **Story 3.1**: 테이블 초기 설정 → Step 26, 53
- **Story 3.2**: 테이블 세션 종료 → Step 26, 53
- **Story 3.3**: 과거 주문 내역 조회 → Step 26, 53

### Epic 4: 메뉴 관리 (Menu Management)
- **Story 4.1**: 메뉴 등록 → Step 19, 22, 54
- **Story 4.2**: 메뉴 수정 → Step 19, 54
- **Story 4.3**: 메뉴 삭제 → Step 19, 54
- **Story 4.4**: 메뉴 순서 조정 → Step 19, 54

---

## 기술 스택

### Backend
- **Framework**: FastAPI 0.100+
- **ASGI Server**: Uvicorn
- **ORM**: SQLAlchemy 2.0+
- **Migration**: Alembic
- **Database**: PostgreSQL 14+
- **Auth**: PyJWT, passlib (bcrypt)
- **Validation**: Pydantic
- **Testing**: pytest, pytest-cov

### Frontend
- **Framework**: React 18+
- **Build Tool**: Vite
- **HTTP Client**: Axios
- **State Management**: React Context API
- **Routing**: React Router v6
- **UI**: Tailwind CSS
- **i18n**: react-i18next
- **Testing**: Jest, React Testing Library

### Infrastructure
- **Web Server**: Nginx
- **Process Manager**: systemd
- **Cloud Storage**: AWS S3 (boto3)
- **Secrets**: AWS Secrets Manager (프로덕션)

---

## 의존성

### Backend Dependencies (requirements.txt)
```
fastapi==0.100.0
uvicorn[standard]==0.23.0
sqlalchemy==2.0.20
alembic==1.11.0
psycopg2-binary==2.9.7
pydantic==2.0.0
pyjwt==2.8.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
boto3==1.28.0
pytest==7.4.0
pytest-cov==4.1.0
httpx==0.24.1
```

### Frontend Dependencies (package.json)
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.14.0",
    "axios": "^1.4.0",
    "react-i18next": "^13.0.0",
    "i18next": "^23.0.0",
    "js-cookie": "^3.0.5"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.0.0",
    "vite": "^4.4.0",
    "tailwindcss": "^3.3.0",
    "eslint": "^8.45.0",
    "jest": "^29.6.0",
    "@testing-library/react": "^14.0.0"
  }
}
```

---

## 테스트 전략

### Unit Tests
- Service Layer 메서드 단위 테스트
- 커버리지 목표: 70-90%

### Integration Tests
- API 엔드포인트 통합 테스트
- Database 통합 테스트

### E2E Tests (선택사항)
- 주요 사용자 시나리오 테스트

---

## 보안 고려사항

### 환경 변수
- 민감 정보는 환경 변수로 관리
- `.env.example` 제공, `.env`는 .gitignore

### 비밀번호
- bcrypt 해싱 (최소 10 rounds)
- 평문 비밀번호 저장 금지

### JWT
- 16시간 만료
- HTTP-only Cookies 저장
- Secure 플래그 (HTTPS)

### SQL Injection
- ORM 사용 (SQLAlchemy)
- Prepared Statements

---

## 다음 단계

Plan 승인 후 Phase 1부터 순차적으로 코드 생성을 시작합니다.

**예상 소요 시간**: 각 Phase별 1-2시간, 총 14-21일 (실제 개발 기준)

**코드 생성 방식**: 각 Step을 순차적으로 실행하며, 완료 시마다 체크박스 업데이트

---

모든 질문에 답변하신 후 Plan 승인을 요청합니다.
