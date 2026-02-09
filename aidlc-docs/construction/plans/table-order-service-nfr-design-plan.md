# NFR Design Plan - Table Order Service

## 목적
Table Order Service의 NFR 요구사항을 설계 패턴과 논리적 컴포넌트로 구체화합니다.

---

## NFR Design 질문

아래 질문들에 답변하여 NFR 설계 패턴과 논리적 컴포넌트를 결정해주세요.

---

## 1. 에러 처리 및 복원력 패턴 (Resilience Patterns)

### Question 1.1: API 에러 응답 표준화
API 에러 응답 형식을 어떻게 표준화할까요?

A) Basic - HTTP 상태 코드 + 간단한 메시지
B) Standard - HTTP 상태 코드 + 에러 코드 + 메시지 + 타임스탬프
C) Detailed - HTTP 상태 코드 + 에러 코드 + 메시지 + 타임스탬프 + 상세 정보 + 추적 ID
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 1.2: 데이터베이스 연결 실패 처리
데이터베이스 연결 실패 시 어떻게 처리할까요?

A) Fail Fast - 즉시 에러 반환
B) Retry - 재시도 (최대 3회, 지수 백오프)
C) Circuit Breaker - 연속 실패 시 일시적으로 요청 차단
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 1.3: 외부 서비스 실패 처리 (Cloud Storage)
이미지 업로드 실패 시 어떻게 처리할까요?

A) Fail - 에러 반환 (메뉴 등록 실패)
B) Fallback - 기본 이미지 사용 (메뉴 등록 성공)
C) Retry + Fallback - 재시도 후 실패 시 기본 이미지
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 1.4: SSE 연결 끊김 처리
SSE 연결이 끊겼을 때 어떻게 처리할까요?

A) Manual Reconnect - 사용자가 수동으로 재연결
B) Auto Reconnect - 자동 재연결 (최대 3회)
C) Auto Reconnect + Polling Fallback - 재연결 실패 시 폴링으로 전환
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## 2. 성능 최적화 패턴 (Performance Patterns)

### Question 2.1: 데이터베이스 쿼리 최적화
N+1 쿼리 문제를 어떻게 해결할까요?

A) No Optimization - 기본 쿼리만 사용
B) Eager Loading - JOIN 또는 prefetch 사용
C) Lazy Loading + Caching - 필요 시 로드 + 캐싱
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 2.2: 메뉴 데이터 캐싱
메뉴 데이터를 캐싱할까요?

A) No Caching - 매번 데이터베이스 조회
B) In-Memory Caching - 애플리케이션 메모리에 캐싱
C) Redis Caching - Redis를 사용한 분산 캐싱
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 2.3: API 응답 페이지네이션
주문 목록 조회 시 페이지네이션을 적용할까요?

A) No Pagination - 모든 데이터 반환
B) Offset-based - LIMIT/OFFSET 사용
C) Cursor-based - 커서 기반 페이지네이션
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 3. 보안 패턴 (Security Patterns)

### Question 3.1: JWT 토큰 저장 위치
JWT 토큰을 어디에 저장할까요?

A) LocalStorage - 브라우저 LocalStorage
B) SessionStorage - 브라우저 SessionStorage
C) HTTP-only Cookies - HTTP-only 플래그가 설정된 쿠키
D) Memory Only - 메모리에만 저장 (새로고침 시 재로그인)
E) Other (please describe after [Answer]: tag below)

[Answer]: C

---

### Question 3.2: CORS 정책
CORS(Cross-Origin Resource Sharing) 정책을 어떻게 설정할까요?

A) Allow All - 모든 Origin 허용 (*)
B) Whitelist - 특정 Origin만 허용 (프론트엔드 도메인)
C) Dynamic - 환경별로 다른 Origin 허용
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 3.3: Rate Limiting
API Rate Limiting을 적용할까요?

A) No Rate Limiting - 제한 없음
B) Basic - IP 기반 제한 (예: 100 req/min)
C) Advanced - 사용자별 제한 + IP 기반 제한
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 3.4: SQL Injection 방지
SQL Injection을 어떻게 방지할까요?

A) ORM Only - ORM(SQLAlchemy)만 사용 (Raw SQL 금지)
B) Parameterized Queries - 파라미터화된 쿼리 사용
C) ORM + Input Validation - ORM + 입력 검증
D) Other (please describe after [Answer]: tag below)

[Answer]: C

---

## 4. 로깅 및 모니터링 패턴 (Logging & Monitoring Patterns)

### Question 4.1: 로그 레벨 전략
프로덕션 환경에서 어떤 로그 레벨을 사용할까요?

A) DEBUG - 모든 로그 기록
B) INFO - 일반 정보 이상 기록
C) WARNING - 경고 이상 기록
D) ERROR - 에러만 기록
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 4.2: 구조화된 로깅
로그를 구조화할까요?

A) Plain Text - 일반 텍스트 로그
B) JSON - JSON 형식 로그
C) Hybrid - 개발 환경은 텍스트, 프로덕션은 JSON
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 4.3: 요청 추적
API 요청을 추적할까요?

A) No Tracking - 추적 없음
B) Request ID - 각 요청에 고유 ID 부여
C) Correlation ID - 요청 체인 전체 추적
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 4.4: 성능 메트릭 수집
API 응답 시간을 측정할까요?

A) No Metrics - 측정 없음
B) Basic Logging - 로그에 응답 시간 기록
C) Metrics Library - Prometheus 등 메트릭 라이브러리 사용
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## 5. 데이터 관리 패턴 (Data Management Patterns)

### Question 5.1: 데이터베이스 연결 풀
데이터베이스 연결 풀을 어떻게 설정할까요?

A) Default - 기본 설정 사용
B) Custom - 최소/최대 연결 수 설정 (예: min=5, max=20)
C) Dynamic - 부하에 따라 동적 조정
D) Other (please describe after [Answer]: tag below)

[Answer]: B

**If B or C, please specify**:
- Min connections: [Answer]: 5
- Max connections: [Answer]: 20

---

### Question 5.2: 트랜잭션 격리 수준
트랜잭션 격리 수준을 어떻게 설정할까요?

A) Read Uncommitted - 가장 낮은 격리 수준
B) Read Committed - 커밋된 데이터만 읽기 (PostgreSQL 기본값)
C) Repeatable Read - 반복 읽기 보장
D) Serializable - 가장 높은 격리 수준
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 5.3: 소프트 삭제 vs 하드 삭제
데이터 삭제 방식을 어떻게 할까요?

A) Hard Delete - 물리적 삭제
B) Soft Delete - 논리적 삭제 (deleted_at 플래그)
C) Hybrid - 중요 데이터는 Soft Delete, 나머지는 Hard Delete
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 6. 배포 및 환경 관리 패턴 (Deployment Patterns)

### Question 6.1: 환경 변수 관리
환경 변수를 어떻게 관리할까요?

A) .env File - .env 파일 사용
B) Environment Variables - 시스템 환경 변수
C) AWS Secrets Manager - AWS Secrets Manager 사용
D) Hybrid - 개발은 .env, 프로덕션은 AWS Secrets Manager
E) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 6.2: 설정 파일 관리
애플리케이션 설정을 어떻게 관리할까요?

A) Single Config - 단일 설정 파일
B) Environment-based - 환경별 설정 파일 (dev, prod)
C) Layered - 기본 설정 + 환경별 오버라이드
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 6.3: 헬스 체크 엔드포인트
헬스 체크 엔드포인트를 제공할까요?

A) No Health Check - 헬스 체크 없음
B) Basic - /health 엔드포인트 (200 OK 반환)
C) Detailed - /health 엔드포인트 (DB 연결, 외부 서비스 상태 포함)
D) Other (please describe after [Answer]: tag below)

[Answer]: C

---

## 7. Frontend 패턴 (Frontend Patterns)

### Question 7.1: API 에러 처리
Frontend에서 API 에러를 어떻게 처리할까요?

A) Alert - 브라우저 alert 사용
B) Toast - Toast 알림 사용
C) Error Boundary - React Error Boundary 사용
D) Hybrid - Toast + Error Boundary
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 7.2: 로딩 상태 관리
API 요청 중 로딩 상태를 어떻게 표시할까요?

A) No Loading - 로딩 표시 없음
B) Spinner - 전체 화면 스피너
C) Skeleton - 스켈레톤 UI
D) Progress Bar - 상단 프로그레스 바
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 7.3: 폼 검증
폼 입력 검증을 어떻게 할까요?

A) No Validation - 검증 없음 (서버에서만 검증)
B) Client-side Only - 클라이언트에서만 검증
C) Server-side Only - 서버에서만 검증
D) Both - 클라이언트 + 서버 양쪽 검증
E) Other (please describe after [Answer]: tag below)

[Answer]: D

---

## 실행 계획

답변을 받은 후, 아래 단계를 순서대로 실행합니다.

### Phase 1: 답변 분석
- [x] 모든 답변 수집 완료 확인
- [x] 답변 일관성 검증
- [x] 모호한 답변 확인 및 추가 질문

### Phase 2: 설계 패턴 정의
- [x] 에러 처리 패턴 정의
- [x] 복원력 패턴 정의
- [x] 성능 최적화 패턴 정의
- [x] 보안 패턴 정의
- [x] 로깅 및 모니터링 패턴 정의
- [x] 데이터 관리 패턴 정의
- [x] 배포 패턴 정의
- [x] Frontend 패턴 정의

### Phase 3: 논리적 컴포넌트 정의
- [x] 인프라 컴포넌트 식별 (로드 밸런서, 캐시, 큐 등)
- [x] 미들웨어 컴포넌트 정의
- [x] 외부 서비스 통합 정의
- [x] 컴포넌트 간 통신 패턴 정의

### Phase 4: 아티팩트 생성
- [x] `nfr-design-patterns.md` 생성
- [x] `logical-components.md` 생성

### Phase 5: 검증
- [x] 설계 패턴이 NFR 요구사항을 충족하는지 확인
- [x] 논리적 컴포넌트가 기술 스택과 일치하는지 확인
- [x] Functional Design과의 일관성 확인

---

모든 질문에 답변하신 후 "완료" 또는 "done"이라고 말씀해주세요.
