# Unit of Work Dependency Analysis

## 개요

테이블오더 서비스는 **Single Unit** 구조이므로, Unit 간 의존성은 존재하지 않습니다. 대신 외부 의존성과 내부 구현 순서를 정의합니다.

---

## Unit 목록

| Unit ID | Unit 이름 | Unit 타입 | 의존성 |
|---------|----------|----------|--------|
| table-order-service | Table Order Service | Monolithic Application | External Services |

---

## 외부 의존성

### 1. Database (PostgreSQL/MySQL)
**의존 관계**: Table Order Service → Database

**의존 타입**: 필수 (Critical)

**설명**:
- 모든 데이터 저장 및 조회에 필요
- 애플리케이션 시작 전 Database가 준비되어야 함

**구현 요구사항**:
- Database 서버 설치 및 설정
- 초기 스키마 생성 (마이그레이션 스크립트)
- Connection Pooling 설정

**구현 순서**: 1순위 (가장 먼저 준비)

---

### 2. Cloud Storage (S3/Cloud Storage)
**의존 관계**: Table Order Service → Cloud Storage

**의존 타입**: 필수 (Critical)

**설명**:
- 메뉴 이미지 저장 및 조회에 필요
- Storage Service에서 사용

**구현 요구사항**:
- Cloud Storage 계정 및 버킷 생성
- API Key 또는 IAM Role 설정
- SDK 설치 및 설정

**구현 순서**: 2순위 (Menu Service 구현 전)

---

## 내부 구현 순서

### Phase 1: 기반 구조
**순서**: 1
**기간**: 1-2일

**구현 항목**:
1. 프로젝트 초기 설정
2. 디렉토리 구조 생성
3. Database 스키마 생성
4. 환경 변수 설정
5. 기본 설정 파일 작성

**의존성**: Database 준비 완료

**완료 기준**:
- [ ] 프로젝트 구조 생성 완료
- [ ] Database 연결 테스트 성공
- [ ] 환경 변수 설정 완료

---

### Phase 2: 인증 기능 (Auth Service)
**순서**: 2
**기간**: 1일

**구현 항목**:
1. Auth Service 구현
   - JWT 토큰 생성/검증
   - 비밀번호 해싱/검증
   - 테이블 인증
   - 관리자 인증
2. Auth API 엔드포인트
   - `POST /api/customer/auth/login`
   - `POST /api/admin/auth/login`
3. Auth 테스트

**의존성**: Phase 1 완료

**완료 기준**:
- [ ] Auth Service 메서드 구현 완료
- [ ] JWT 토큰 생성/검증 테스트 통과
- [ ] 비밀번호 해싱 테스트 통과

---

### Phase 3: 메뉴 기능 (Menu Service + Storage Service)
**순서**: 3
**기간**: 1-2일

**구현 항목**:
1. Storage Service 구현
   - 이미지 업로드/삭제
   - Cloud Storage 통합
2. Menu Service 구현
   - 메뉴 CRUD
   - 카테고리 관리
3. Menu API 엔드포인트
   - `GET /api/customer/menus`
   - `GET /api/customer/menus/:id`
   - `POST /api/admin/menus`
   - `PATCH /api/admin/menus/:id`
   - `DELETE /api/admin/menus/:id`
4. Menu 테스트

**의존성**: 
- Phase 2 완료 (Auth Service)
- Cloud Storage 준비 완료

**완료 기준**:
- [ ] Storage Service 이미지 업로드 테스트 통과
- [ ] Menu Service CRUD 테스트 통과
- [ ] Menu API 엔드포인트 테스트 통과

---

### Phase 4: 고객 UI (Customer UI)
**순서**: 4
**기간**: 2-3일

**구현 항목**:
1. Customer UI 컴포넌트
   - 메뉴 화면
   - 장바구니 화면
   - 주문 내역 화면
2. Customer API 클라이언트
3. 자동 로그인 기능
4. Customer UI 테스트

**의존성**: Phase 2, 3 완료 (Auth, Menu API)

**완료 기준**:
- [ ] 메뉴 조회 및 탐색 기능 동작
- [ ] 장바구니 추가/삭제/수량 조절 동작
- [ ] 자동 로그인 기능 동작

---

### Phase 5: 테이블 기능 (Table Service)
**순서**: 5
**기간**: 1일

**구현 항목**:
1. Table Service 구현
   - 테이블 생성/설정
   - 세션 라이프사이클 관리
   - 과거 내역 관리
2. Table API 엔드포인트
   - `GET /api/admin/tables`
   - `POST /api/admin/tables`
   - `PATCH /api/admin/tables/:id`
   - `POST /api/admin/tables/:id/complete-session`
   - `GET /api/admin/tables/:id/history`
3. Table 테스트

**의존성**: Phase 2 완료 (Auth Service)

**완료 기준**:
- [ ] Table Service 메서드 구현 완료
- [ ] 세션 시작/종료 테스트 통과
- [ ] 과거 내역 조회 테스트 통과

---

### Phase 6: 주문 기능 (Order Service)
**순서**: 6
**기간**: 2일

**구현 항목**:
1. Order Service 구현
   - 주문 생성/조회
   - 주문 상태 관리
   - 주문 삭제
2. Order API 엔드포인트
   - `POST /api/customer/orders`
   - `GET /api/customer/orders`
   - `GET /api/customer/orders/:id`
   - `GET /api/admin/orders`
   - `PATCH /api/admin/orders/:id/status`
   - `DELETE /api/admin/orders/:id`
3. Order 테스트

**의존성**: Phase 3, 5 완료 (Menu, Table Service)

**완료 기준**:
- [ ] Order Service 메서드 구현 완료
- [ ] 주문 생성 테스트 통과
- [ ] 주문 상태 변경 테스트 통과

---

### Phase 7: 실시간 통신 (SSE Service)
**순서**: 7
**기간**: 1-2일

**구현 항목**:
1. SSE Service 구현
   - SSE 연결 관리
   - 이벤트 브로드캐스트
2. SSE API 엔드포인트
   - `GET /api/admin/orders/stream`
3. Order Service와 SSE 통합
4. SSE 테스트

**의존성**: Phase 6 완료 (Order Service)

**완료 기준**:
- [ ] SSE 연결 생성 테스트 통과
- [ ] 이벤트 브로드캐스트 테스트 통과
- [ ] 신규 주문 시 SSE 이벤트 발생 확인

---

### Phase 8: 관리자 UI (Admin UI)
**순서**: 8
**기간**: 3-4일

**구현 항목**:
1. Admin UI 컴포넌트
   - 로그인 화면
   - 주문 대시보드 (SSE 연동)
   - 테이블 관리 화면
   - 메뉴 관리 화면
2. Admin API 클라이언트
3. SSE 클라이언트 연동
4. Admin UI 테스트

**의존성**: Phase 2, 3, 5, 6, 7 완료 (모든 Backend 기능)

**완료 기준**:
- [ ] 관리자 로그인 기능 동작
- [ ] 실시간 주문 모니터링 동작 (SSE)
- [ ] 테이블 관리 기능 동작
- [ ] 메뉴 관리 기능 동작

---

### Phase 9: 통합 및 테스트
**순서**: 9
**기간**: 2-3일

**구현 항목**:
1. 전체 통합 테스트
2. E2E 테스트
3. 성능 테스트
4. 보안 테스트
5. 버그 수정

**의존성**: Phase 1-8 모두 완료

**완료 기준**:
- [ ] 모든 User Stories Acceptance Criteria 충족
- [ ] E2E 테스트 통과
- [ ] 성능 목표 달성 (API < 500ms, SSE < 2초)
- [ ] 보안 요구사항 충족

---

### Phase 10: 배포 준비
**순서**: 10
**기간**: 1일

**구현 항목**:
1. 배포 스크립트 작성
2. 환경 변수 설정 가이드
3. API 문서 생성 (OpenAPI/Swagger)
4. 빌드 및 테스트 지침 작성
5. 배포 가이드 작성

**의존성**: Phase 9 완료

**완료 기준**:
- [ ] 배포 스크립트 작성 완료
- [ ] API 문서 생성 완료
- [ ] 모든 문서 작성 완료

---

## 구현 순서 다이어그램

```
Phase 1: 기반 구조 (1-2일)
    │
    ▼
Phase 2: Auth Service (1일)
    │
    ├──────────────────────────┐
    │                          │
    ▼                          ▼
Phase 3: Menu + Storage    Phase 5: Table Service
Service (1-2일)            (1일)
    │                          │
    ▼                          │
Phase 4: Customer UI           │
(2-3일)                        │
    │                          │
    └──────────┬───────────────┘
               │
               ▼
        Phase 6: Order Service (2일)
               │
               ▼
        Phase 7: SSE Service (1-2일)
               │
               ▼
        Phase 8: Admin UI (3-4일)
               │
               ▼
        Phase 9: 통합 및 테스트 (2-3일)
               │
               ▼
        Phase 10: 배포 준비 (1일)
```

**총 예상 기간**: 14-21일

---

## 의존성 매트릭스

### Service 간 의존성

| From Service | To Service | Dependency Type | Notes |
|-------------|-----------|-----------------|-------|
| Order Service | Menu Service | 필수 | 메뉴 정보 조회 |
| Order Service | Table Service | 필수 | 테이블 세션 확인 |
| Order Service | SSE Service | 선택 | 실시간 이벤트 발생 |
| Menu Service | Storage Service | 필수 | 이미지 업로드/삭제 |
| Table Service | Auth Service | 필수 | 비밀번호 해싱 |
| Table Service | Order Service | 필수 | 주문 조회 |
| Customer API | Auth Service | 필수 | JWT 검증 |
| Customer API | Menu Service | 필수 | 메뉴 조회 |
| Customer API | Order Service | 필수 | 주문 생성/조회 |
| Admin API | Auth Service | 필수 | JWT 검증 |
| Admin API | Order Service | 필수 | 주문 관리 |
| Admin API | Table Service | 필수 | 테이블 관리 |
| Admin API | Menu Service | 필수 | 메뉴 관리 |
| Admin API | SSE Service | 필수 | 실시간 통신 |

---

### UI 간 의존성

| From UI | To API | Dependency Type | Notes |
|---------|--------|-----------------|-------|
| Customer UI | Customer API | 필수 | 모든 고객 기능 |
| Admin UI | Admin API | 필수 | 모든 관리자 기능 |
| Admin UI | SSE Endpoint | 필수 | 실시간 주문 모니터링 |

---

## 통합 지점

### 1. Customer UI ↔ Customer API
**통합 방식**: HTTPS REST API

**통합 시점**: Phase 4 (Customer UI 구현 시)

**테스트 항목**:
- 메뉴 조회 API 호출
- 주문 생성 API 호출
- 주문 내역 조회 API 호출
- JWT 토큰 자동 전송

---

### 2. Admin UI ↔ Admin API
**통합 방식**: HTTPS REST API + SSE

**통합 시점**: Phase 8 (Admin UI 구현 시)

**테스트 항목**:
- 관리자 로그인 API 호출
- 주문 조회 API 호출
- 주문 상태 변경 API 호출
- 테이블 관리 API 호출
- 메뉴 관리 API 호출
- SSE 연결 및 이벤트 수신

---

### 3. Order Service ↔ SSE Service
**통합 방식**: 직접 함수 호출 (이벤트 발생)

**통합 시점**: Phase 7 (SSE Service 구현 시)

**테스트 항목**:
- 주문 생성 시 SSE 이벤트 발생
- 주문 상태 변경 시 SSE 이벤트 발생
- 주문 삭제 시 SSE 이벤트 발생

---

### 4. Backend ↔ Database
**통합 방식**: ORM 또는 Raw SQL

**통합 시점**: Phase 1 (기반 구조 구축 시)

**테스트 항목**:
- Database 연결 테스트
- 스키마 생성 테스트
- CRUD 작업 테스트
- 트랜잭션 테스트

---

### 5. Storage Service ↔ Cloud Storage
**통합 방식**: SDK API 호출

**통합 시점**: Phase 3 (Menu Service 구현 시)

**테스트 항목**:
- 이미지 업로드 테스트
- 이미지 URL 조회 테스트
- 이미지 삭제 테스트

---

## 리스크 및 완화 전략

### 리스크 1: Service 간 의존성 복잡도
**영향**: Order Service가 Menu, Table, SSE Service에 의존

**완화 전략**:
- 의존성 순서대로 순차 구현
- 각 Service 완성 후 충분한 테스트 수행
- Mock 객체를 사용한 단위 테스트

---

### 리스크 2: SSE 통합 복잡도
**영향**: Admin UI와 Backend 간 실시간 통신 구현

**완화 전략**:
- 초기 단계에서 SSE 인프라 구축
- SSE 연결 관리 및 재연결 메커니즘 구현
- 충분한 통합 테스트 수행

---

### 리스크 3: 통합 테스트 복잡도
**영향**: 전체 시스템 통합 시 예상치 못한 이슈 발생 가능

**완화 전략**:
- 각 Phase 완성 시마다 통합 테스트 수행
- E2E 테스트 시나리오 사전 정의
- 조기 발견 및 수정

---

## 의존성 요약

**외부 의존성**:
- Database (PostgreSQL/MySQL) - 필수
- Cloud Storage (S3/Cloud Storage) - 필수

**내부 구현 순서**:
1. 기반 구조 → 2. Auth → 3. Menu + Storage → 4. Customer UI → 5. Table → 6. Order → 7. SSE → 8. Admin UI → 9. 통합 테스트 → 10. 배포 준비

**총 Phase 수**: 10개

**총 예상 기간**: 14-21일

**핵심 통합 지점**: 5개 (Customer UI-API, Admin UI-API, Order-SSE, Backend-DB, Storage-Cloud)
