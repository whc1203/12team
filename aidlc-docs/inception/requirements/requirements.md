# 테이블오더 서비스 요구사항 명세서

## Intent Analysis

### User Request
테이블오더 서비스 구축 - 디지털 주문 시스템을 통해 고객에게는 편리한 주문 경험을, 매장 운영자에게는 효율적인 운영 환경을 제공하는 차세대 테이블오더 플랫폼

### Request Type
New Project (Greenfield)

### Scope Estimate
System-wide - 고객용 인터페이스, 관리자용 인터페이스, 서버 시스템, 데이터 저장소를 포함한 전체 시스템 구축

### Complexity Estimate
Complex - 실시간 통신(SSE), 세션 관리, 다중 사용자 인터페이스, 데이터 동기화 등 다양한 기술적 고려사항 포함

---

## 1. 프로젝트 개요

### 1.1 서비스 비전
디지털 주문 시스템을 통해 고객에게는 편리한 주문 경험을, 매장 운영자에게는 효율적인 운영 환경을 제공하는 차세대 테이블오더 플랫폼

### 1.2 핵심 가치 제안

**고객 관점**
- 대기 시간 없는 즉시 주문
- 직관적이고 사용하기 쉬운 인터페이스

**매장 운영자 관점**
- 인건비 절감 및 운영 효율성 증대
- 실시간 주문 관리 및 모니터링

**시장 차별화**
- 다양한 업종에 적용 가능한 유연한 구조
- 직관적인 관리자 도구

---

## 2. 기술 스택 및 아키텍처

### 2.1 Technology Stack
- **Frontend**: React/Vue/Angular
- **Backend**: Python (Django/Flask)
- **Database**: Relational Database (PostgreSQL/MySQL)
- **Cloud Platform**: AWS/Azure/GCP
- **Real-time Communication**: Server-Sent Events (SSE)
- **Authentication**: JWT (JSON Web Token)
- **Image Storage**: Cloud Storage (S3, Cloud Storage 등)

### 2.2 Deployment Architecture
- **Target Environment**: Cloud Platform (AWS, Azure, GCP)
- **Scale**: 소규모 매장 (1-10개 테이블)
- **Logging**: 중앙 집중식 로깅 (ELK, CloudWatch 등)
- **API Documentation**: OpenAPI/Swagger

### 2.3 Development Strategy
- **Development Priority**: 병렬 개발 (Frontend/Backend 동시)
- **Testing Strategy**: Unit Test + Integration Test + E2E Test
- **UI Design**: 태블릿 전용 (고정 해상도)

---

## 3. 기능 요구사항 (Functional Requirements)

### 3.1 고객용 기능 (Customer Features)

#### FR-1: 테이블 태블릿 자동 로그인 및 세션 관리
**우선순위**: 필수 (MVP)

**기능 설명**:
고객이 별도 로그인 절차 없이 즉시 주문할 수 있도록 자동 인증 제공

**상세 요구사항**:
- **초기 설정 (관리자가 1회 수행)**:
  - 매장 식별자 입력
  - 테이블 번호 입력
  - 테이블 비밀번호 입력
  - 로그인 정보를 Browser Cookies에 저장
- **자동 로그인**:
  - 1회 로그인 성공 후, 저장된 정보로 자동 로그인
  - 16시간 세션 유지 (JWT 토큰 기반)

**Acceptance Criteria**:
- 관리자가 테이블 초기 설정을 완료할 수 있어야 함
- 설정 정보가 Browser Cookies에 안전하게 저장되어야 함
- 페이지 새로고침 시에도 자동 로그인이 유지되어야 함
- 16시간 후 자동 로그아웃되어야 함

---

#### FR-2: 메뉴 조회 및 탐색
**우선순위**: 필수 (MVP)

**기능 설명**:
고객이 매장의 메뉴를 쉽게 탐색하고 선택할 수 있도록 지원

**상세 요구사항**:
- **기본 화면**: 메뉴 화면이 기본 화면으로 항상 표시
- 카테고리별 메뉴 분류 및 표시
- 메뉴 상세 정보 표시:
  - 메뉴명
  - 가격
  - 메뉴 설명
  - 메뉴 이미지 (Cloud Storage에서 로드)
- 카테고리 간 빠른 이동

**UI/UX 요구사항**:
- 카드 형태의 메뉴 레이아웃
- 터치 친화적인 버튼 크기 (최소 44x44px)
- 명확한 시각적 계층 구조
- 태블릿 전용 고정 해상도

**Acceptance Criteria**:
- 메뉴 화면이 로그인 후 기본 화면으로 표시되어야 함
- 카테고리별로 메뉴가 정확히 분류되어 표시되어야 함
- 메뉴 이미지가 Cloud Storage에서 정상적으로 로드되어야 함
- 터치 인터페이스가 44x44px 이상의 버튼 크기를 유지해야 함


---

#### FR-3: 장바구니 관리
**우선순위**: 필수 (MVP)

**기능 설명**:
주문 전 선택한 메뉴를 임시 저장하고 수정할 수 있는 기능

**상세 요구사항**:
- 메뉴 추가/삭제
- 수량 조절 (증가/감소)
- 총 금액 실시간 계산
- 장바구니 비우기
- Browser Cookies에 로컬 저장 (페이지 새로고침 시에도 유지)

**데이터 관리**:
- 클라이언트 측 임시 저장 (페이지 새로고침 시에도 유지)
- 서버 전송은 주문 확정 시에만 수행

**Acceptance Criteria**:
- 메뉴를 장바구니에 추가/삭제할 수 있어야 함
- 수량을 증가/감소시킬 수 있어야 함
- 총 금액이 실시간으로 정확히 계산되어야 함
- 페이지 새로고침 후에도 장바구니 내용이 유지되어야 함
- 장바구니를 한 번에 비울 수 있어야 함

---

#### FR-4: 주문 생성
**우선순위**: 필수 (MVP)

**기능 설명**:
장바구니의 메뉴를 실제 주문으로 전환

**상세 요구사항**:
- 주문 내역 최종 확인
- 주문 확정 버튼
- **주문 성공 플로우**:
  - 주문 번호 표시 (5초간)
  - 장바구니 자동 비우기
  - 메뉴 화면으로 자동 리다이렉트
- 주문 실패 시 에러 메시지 표시 및 장바구니 유지

**주문 정보 포함 항목**:
- 매장 식별 정보
- 테이블 식별 정보
- 주문 메뉴 목록 (메뉴명, 수량, 단가)
- 총 주문 금액
- 세션 ID (테이블 세션 추적용)

**Acceptance Criteria**:
- 주문 확정 전 최종 확인 화면이 표시되어야 함
- 주문 성공 시 주문 번호가 5초간 표시되어야 함
- 주문 성공 후 장바구니가 자동으로 비워져야 함
- 주문 성공 후 메뉴 화면으로 자동 리다이렉트되어야 함
- 주문 실패 시 에러 메시지가 표시되고 장바구니가 유지되어야 함

---

#### FR-5: 주문 내역 조회
**우선순위**: 필수 (MVP)

**기능 설명**:
현재 테이블의 주문 이력을 확인

**상세 요구사항**:
- 주문 시간 순 정렬 (최신순)
- 주문별 상세 정보 표시:
  - 주문 번호
  - 주문 시각
  - 주문 메뉴 및 수량
  - 주문 금액
  - 주문 상태 (대기중/준비중/완료)
- 주문 상태 실시간 업데이트 (선택사항)

**데이터 필터링**:
- **현재 테이블 세션 주문만 표시** (이전 식사 세션 제외)
- 매장 이용 완료 처리된 주문은 제외
- 페이지네이션 또는 무한 스크롤

**Acceptance Criteria**:
- 현재 테이블 세션의 주문만 표시되어야 함
- 주문이 최신순으로 정렬되어야 함
- 주문 상태가 정확히 표시되어야 함
- 매장 이용 완료된 주문은 표시되지 않아야 함

---

### 3.2 관리자용 기능 (Admin Features)

#### FR-6: 매장 인증
**우선순위**: 필수 (MVP)

**기능 설명**:
관리자가 자신의 매장 관리 시스템에 접근

**상세 요구사항**:
- 매장 식별자 입력
- 사용자명 및 비밀번호 입력
- **세션 관리**:
  - 16시간 세션 유지
  - JWT 토큰 기반 인증
  - 브라우저 새로고침 시 세션 유지
  - 16시간 후 자동 로그아웃

**보안 요구사항**:
- 비밀번호 안전한 저장 (bcrypt 해싱)
- 로그인 시도 제한
- JWT 토큰 기반 인증

**Acceptance Criteria**:
- 매장 식별자, 사용자명, 비밀번호로 로그인할 수 있어야 함
- 로그인 성공 시 JWT 토큰이 발급되어야 함
- 16시간 동안 세션이 유지되어야 함
- 브라우저 새로고침 시에도 로그인 상태가 유지되어야 함
- 16시간 후 자동으로 로그아웃되어야 함
- 비밀번호가 bcrypt로 해싱되어 저장되어야 함


---

#### FR-7: 실시간 주문 모니터링
**우선순위**: 필수 (MVP)

**기능 설명**:
들어오는 주문을 실시간으로 확인하고 관리

**상세 요구사항**:
- **주문 목록 실시간 업데이트** (Server-Sent Events 사용)
- **그리드/대시보드 레이아웃**:
  - 테이블별 카드 형태 표시
  - 각 테이블 카드에 총 주문액 표시
  - 최신 주문 n개 미리보기
- 주문별 상세 정보 표시:
  - 테이블 번호
  - 주문 번호
  - 주문 시각
  - 주문 메뉴 및 수량 (축약)
  - 총 금액
- **주문 카드 클릭 시**: 전체 메뉴 목록 상세 보기
- 주문 상태 변경 (대기중/준비중/완료) - 관리자만 권한 보유
- 신규 주문 시각적 강조 (색상 변경, 애니메이션)

**업데이트 방식**:
- Server-Sent Events (SSE) 기반 실시간 통신
- 2초 이내 주문 표시

**UI 요구사항**:
- 그리드 형태의 테이블별 레이아웃
- 최신 주문 강조 표시
- 테이블별 필터링 기능

**Acceptance Criteria**:
- SSE를 통해 실시간으로 주문이 업데이트되어야 함
- 신규 주문이 2초 이내에 표시되어야 함
- 테이블별 카드에 총 주문액이 정확히 표시되어야 함
- 주문 카드 클릭 시 전체 메뉴 목록이 표시되어야 함
- 관리자가 주문 상태를 변경할 수 있어야 함
- 신규 주문이 시각적으로 강조되어야 함

---

#### FR-8: 테이블 관리
**우선순위**: 필수 (MVP)

**기능 설명**:
테이블별 주문 상태 관리 및 세션 라이프사이클 관리

**상세 요구사항**:

**1. 테이블 태블릿 초기 설정**:
- 테이블 번호 및 테이블 비밀번호 설정
- 16시간 세션 생성
- 설정 정보 저장 및 자동 로그인 활성화

**2. 주문 삭제 (직권 수정)**:
- 특정 주문 삭제 버튼
- 확인 팝업 표시
- 주문 즉시 삭제
- 테이블 총 주문액 재계산
- 성공/실패 피드백

**3. 테이블 세션 처리**:
- 테이블 세션 시작(세션의 첫 주문) 및 종료 관리(테이블 이용 완료)
- 확인 팝업 표시
- 테이블 세션 종료(이용 완료) 시, 해당 세션의 주문 내역을 과거 이력으로 이동
- 테이블 세션 종료(이용 완료) 시, 테이블 현재 주문 목록 및 총 주문액 0으로 리셋
- 새 고객이 이전 주문 내역 없이 시작 가능
- 성공/실패 피드백

**4. 과거 주문 내역 조회**:
- "과거 내역" 버튼
- 테이블별 과거 주문 목록 표시 (시간 역순)
- 각 주문 정보: 주문 번호, 시각, 메뉴 목록, 총 금액, 매장 이용 완료 시각
- 날짜 필터링 기능
- "닫기" 버튼으로 대시보드 복귀

**데이터 관리**:
- 주문 이력 데이터베이스 저장 (OrderHistory 테이블)
- 세션 ID로 주문 그룹화
- 완료 시각 기록

**Acceptance Criteria**:
- 관리자가 테이블 초기 설정을 완료할 수 있어야 함
- 주문 삭제 시 확인 팝업이 표시되어야 함
- 주문 삭제 후 총 주문액이 재계산되어야 함
- 테이블 이용 완료 시 주문 내역이 과거 이력으로 이동해야 함
- 테이블 이용 완료 후 현재 주문 목록이 0으로 리셋되어야 함
- 과거 주문 내역을 조회할 수 있어야 함
- 날짜 필터링이 정상 작동해야 함

---

#### FR-9: 메뉴 관리
**우선순위**: 필수 (MVP)

**기능 설명**:
메뉴 정보를 동적으로 관리

**상세 요구사항**:
- 메뉴 조회 (카테고리별)
- 메뉴 등록:
  - 메뉴명
  - 가격
  - 설명
  - 카테고리
  - 이미지 URL (Cloud Storage 업로드)
- 메뉴 수정
- 메뉴 삭제
- 메뉴 노출 순서 조정

**데이터 검증**:
- 필수 필드 검증
- 가격 범위 검증

**Acceptance Criteria**:
- 관리자가 메뉴를 등록/수정/삭제할 수 있어야 함
- 메뉴 이미지를 Cloud Storage에 업로드할 수 있어야 함
- 카테고리별로 메뉴를 조회할 수 있어야 함
- 메뉴 노출 순서를 조정할 수 있어야 함
- 필수 필드가 누락되면 에러 메시지가 표시되어야 함

---

## 4. 비기능 요구사항 (Non-Functional Requirements)

### NFR-1: 성능 (Performance)
- **응답 시간**: API 응답 시간 < 500ms (95 percentile)
- **실시간 업데이트**: SSE를 통한 주문 업데이트 < 2초
- **동시 사용자**: 최소 50명의 동시 사용자 지원 (소규모 매장 기준)
- **데이터베이스 쿼리**: 복잡한 쿼리 < 1초

### NFR-2: 보안 (Security)
- **인증**: JWT 토큰 기반 인증
- **비밀번호**: bcrypt 해싱 (최소 10 rounds)
- **세션 관리**: 16시간 세션 타임아웃
- **HTTPS**: 모든 통신은 HTTPS를 통해 암호화
- **입력 검증**: 모든 사용자 입력에 대한 서버 측 검증
- **SQL Injection 방지**: Prepared Statements 사용

### NFR-3: 확장성 (Scalability)
- **수평 확장**: 클라우드 환경에서 수평 확장 가능한 아키텍처
- **데이터베이스**: Connection pooling 사용
- **캐싱**: 메뉴 데이터 캐싱 (Redis 등)

### NFR-4: 가용성 (Availability)
- **목표 가동률**: 99% 이상
- **에러 처리**: 모든 에러에 대한 적절한 에러 메시지 및 로깅
- **장애 복구**: 자동 재시도 메커니즘

### NFR-5: 사용성 (Usability)
- **터치 인터페이스**: 최소 44x44px 버튼 크기
- **반응 속도**: 사용자 액션에 대한 즉각적인 피드백
- **에러 메시지**: 명확하고 이해하기 쉬운 에러 메시지
- **접근성**: WCAG 2.1 Level AA 준수 (가능한 범위 내)

### NFR-6: 유지보수성 (Maintainability)
- **코드 품질**: Linting 및 코드 포맷팅 도구 사용
- **문서화**: OpenAPI/Swagger를 통한 API 문서화
- **테스트**: Unit Test + Integration Test + E2E Test
- **로깅**: 중앙 집중식 로깅 (ELK, CloudWatch 등)
- **모니터링**: 애플리케이션 성능 모니터링

### NFR-7: 호환성 (Compatibility)
- **브라우저**: Chrome, Safari, Firefox 최신 버전
- **디바이스**: 태블릿 전용 (고정 해상도)


---

## 5. 제약사항 (Constraints)

### 5.1 제외 기능 (구현하지 않음)

#### 결제 관련
- 실제 결제 처리 (카드, 현금, 디지털 지갑)
- 결제 게이트웨이 연동 (PG사 연동)
- 영수증 발행 및 출력
- 환불 처리
- 포인트/쿠폰 시스템

#### 인증 및 보안
- 복잡한 사용자 인증 (OAuth, SNS 로그인)
- 다단계 인증 (2FA, OTP)

#### 파일 및 컨텐츠 관리
- 이미지 리사이징/최적화
- 컨텐츠 관리 시스템
- 광고 기능

#### 알림 시스템
- 푸시 알림 (모바일, 브라우저)
- SMS 알림
- 이메일 발송
- 소리/진동 알림

#### 주방 기능
- 주문 내역 주방 전달
- 주방 식재료 재고 관리

#### 고급 기능
- 데이터 분석 및 대시보드
- 매출 리포트 생성
- 재고 관리 시스템
- 직원 관리 및 권한 설정
- 예약 시스템
- 고객 리뷰 시스템
- 다국어 기능

#### 외부 연동
- 배달 플랫폼 연동
- POS 시스템 연동
- 소셜 미디어 공유
- 지도 API
- 번역 API

---

## 6. 데이터 모델 개요

### 6.1 주요 엔티티

#### Store (매장)
- store_id (PK)
- store_name
- store_identifier (unique)
- created_at
- updated_at

#### Admin (관리자)
- admin_id (PK)
- store_id (FK)
- username
- password_hash
- created_at
- updated_at

#### Table (테이블)
- table_id (PK)
- store_id (FK)
- table_number
- table_password_hash
- created_at
- updated_at

#### TableSession (테이블 세션)
- session_id (PK)
- table_id (FK)
- session_token (JWT)
- start_time
- end_time
- is_active

#### MenuCategory (메뉴 카테고리)
- category_id (PK)
- store_id (FK)
- category_name
- display_order
- created_at
- updated_at

#### MenuItem (메뉴 아이템)
- menu_id (PK)
- category_id (FK)
- menu_name
- price
- description
- image_url
- display_order
- is_available
- created_at
- updated_at

#### Order (주문)
- order_id (PK)
- session_id (FK)
- table_id (FK)
- store_id (FK)
- order_number
- total_amount
- order_status (대기중/준비중/완료)
- created_at
- updated_at

#### OrderItem (주문 아이템)
- order_item_id (PK)
- order_id (FK)
- menu_id (FK)
- menu_name (snapshot)
- quantity
- unit_price (snapshot)
- subtotal

#### OrderHistory (주문 이력)
- history_id (PK)
- session_id (FK)
- order_id (FK)
- completed_at
- archived_data (JSON)

---

## 7. API 엔드포인트 개요

### 7.1 고객용 API

#### 인증
- `POST /api/customer/auth/login` - 테이블 로그인
- `POST /api/customer/auth/refresh` - 토큰 갱신

#### 메뉴
- `GET /api/customer/menus` - 메뉴 목록 조회
- `GET /api/customer/menus/:id` - 메뉴 상세 조회

#### 주문
- `POST /api/customer/orders` - 주문 생성
- `GET /api/customer/orders` - 현재 세션 주문 내역 조회
- `GET /api/customer/orders/:id` - 주문 상세 조회

### 7.2 관리자용 API

#### 인증
- `POST /api/admin/auth/login` - 관리자 로그인
- `POST /api/admin/auth/refresh` - 토큰 갱신

#### 주문 모니터링
- `GET /api/admin/orders` - 전체 주문 목록 조회
- `GET /api/admin/orders/stream` - SSE 실시간 주문 스트림
- `PATCH /api/admin/orders/:id/status` - 주문 상태 변경
- `DELETE /api/admin/orders/:id` - 주문 삭제

#### 테이블 관리
- `GET /api/admin/tables` - 테이블 목록 조회
- `POST /api/admin/tables` - 테이블 생성
- `PATCH /api/admin/tables/:id` - 테이블 설정 수정
- `POST /api/admin/tables/:id/complete-session` - 테이블 세션 종료
- `GET /api/admin/tables/:id/history` - 테이블 과거 주문 내역 조회

#### 메뉴 관리
- `GET /api/admin/menus` - 메뉴 목록 조회
- `POST /api/admin/menus` - 메뉴 등록
- `PATCH /api/admin/menus/:id` - 메뉴 수정
- `DELETE /api/admin/menus/:id` - 메뉴 삭제
- `PATCH /api/admin/menus/reorder` - 메뉴 순서 변경

#### 카테고리 관리
- `GET /api/admin/categories` - 카테고리 목록 조회
- `POST /api/admin/categories` - 카테고리 생성
- `PATCH /api/admin/categories/:id` - 카테고리 수정
- `DELETE /api/admin/categories/:id` - 카테고리 삭제

---

## 8. 용어 정의

- **MVP**: Minimum Viable Product (최소 기능 제품)
- **API**: Application Programming Interface
- **UI/UX**: User Interface / User Experience
- **SSE**: Server-Sent Events (서버에서 클라이언트로 단방향 실시간 통신)
- **JWT**: JSON Web Token (토큰 기반 인증)
- **테이블 세션**: 특정 테이블에 고객이 앉아서 첫 주문 시작 후부터 해당 테이블 이용 완료 처리까지의 시간. 세션 종료 후 다른 고객의 첫 주문 시작 시, 새로운 세션 시작.

---

## 9. 요구사항 요약

### 9.1 핵심 기능 (MVP 범위)

**고객용**:
1. 테이블 태블릿 자동 로그인 및 세션 관리
2. 메뉴 조회 및 탐색
3. 장바구니 관리
4. 주문 생성
5. 주문 내역 조회 (현재 세션만)

**관리자용**:
1. 매장 인증 (16시간 세션)
2. 실시간 주문 모니터링 (그리드 레이아웃, SSE)
3. 테이블 관리 (초기 설정, 주문 삭제, 매장 이용 완료, 과거 내역 조회)
4. 메뉴 관리 (CRUD)

### 9.2 기술적 특징
- Python (Django/Flask) 백엔드
- React/Vue/Angular 프론트엔드
- PostgreSQL/MySQL 데이터베이스
- JWT 인증
- SSE 실시간 통신
- Cloud Storage 이미지 관리
- 중앙 집중식 로깅
- 포괄적인 테스트 전략 (Unit + Integration + E2E)

### 9.3 비기능 요구사항 핵심
- API 응답 시간 < 500ms
- 실시간 업데이트 < 2초
- 99% 가동률
- HTTPS 암호화
- bcrypt 비밀번호 해싱
- 터치 친화적 UI (44x44px 최소 버튼)
