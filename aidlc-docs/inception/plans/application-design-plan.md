# Application Design Plan

## 목적
테이블오더 서비스의 고수준 컴포넌트 아키텍처를 설계하고, 컴포넌트 간 의존성 및 서비스 레이어를 정의합니다.

---

## 설계 질문

아래 질문들에 답변하여 Application Design 방향을 결정해주세요.

---

### Question 1: 아키텍처 스타일
전체 시스템의 아키텍처 스타일을 어떻게 구성하시겠습니까?

A) Monolithic Architecture (단일 애플리케이션)
B) Microservices Architecture (독립적인 서비스들)
C) Modular Monolith (모듈화된 단일 애플리케이션)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 2: Frontend 아키텍처
Frontend 애플리케이션을 어떻게 구성하시겠습니까?

A) Single Page Application (SPA) - 고객용과 관리자용 하나의 앱
B) 두 개의 별도 SPA - 고객용과 관리자용 분리
C) Multi-Page Application (MPA)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 3: Backend API 구조
Backend API를 어떻게 구성하시겠습니까?

A) Single API Server - 모든 엔드포인트를 하나의 서버에서 처리
B) 두 개의 API Server - 고객용 API와 관리자용 API 분리
C) API Gateway + Multiple Services
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 4: 데이터 접근 패턴
데이터베이스 접근을 어떻게 구성하시겠습니까?

A) Direct Database Access - 각 컴포넌트가 직접 DB 접근
B) Repository Pattern - Repository 레이어를 통한 접근
C) ORM (Object-Relational Mapping) - SQLAlchemy, Django ORM 등
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 5: 실시간 통신 구현
SSE(Server-Sent Events) 실시간 통신을 어떻게 구현하시겠습니까?

A) Dedicated SSE Endpoint - 별도의 SSE 전용 엔드포인트
B) Integrated with Main API - 메인 API 서버에 통합
C) Separate Real-time Service - 독립적인 실시간 서비스
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 6: 인증/인가 처리
인증 및 인가를 어떻게 처리하시겠습니까?

A) Centralized Auth Service - 중앙 집중식 인증 서비스
B) Middleware-based - 각 API 서버의 미들웨어에서 처리
C) Decorator/Annotation-based - 함수/메서드 레벨에서 처리
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 7: 비즈니스 로직 레이어
비즈니스 로직을 어떻게 구성하시겠습니까?

A) Service Layer Pattern - 별도의 Service 레이어
B) Domain-Driven Design - Domain Model에 로직 포함
C) Transaction Script - 각 API 핸들러에 로직 포함
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 8: 에러 처리 전략
에러 처리를 어떻게 구성하시겠습니까?

A) Centralized Error Handler - 중앙 집중식 에러 핸들러
B) Per-Component Error Handling - 각 컴포넌트별 에러 처리
C) Middleware-based - 미들웨어에서 에러 처리
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 9: 파일 저장소 통합
이미지 파일 저장소(Cloud Storage)를 어떻게 통합하시겠습니까?

A) Direct Integration - 각 컴포넌트에서 직접 Cloud Storage SDK 사용
B) Storage Service Layer - 별도의 Storage Service 레이어
C) Abstraction Layer - 추상화 레이어로 구현 세부사항 숨김
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 10: 로깅 및 모니터링
로깅 및 모니터링을 어떻게 구성하시겠습니까?

A) Integrated Logging - 애플리케이션 코드에 통합
B) Aspect-Oriented - AOP 방식으로 로깅 분리
C) Middleware-based - 미들웨어에서 로깅 처리
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 실행 계획

답변을 받은 후, 아래 단계를 순서대로 실행합니다.

### Phase 1: 컴포넌트 식별
- [x] 요구사항 및 User Stories 분석
- [x] 주요 기능 영역 식별
- [x] 컴포넌트 후보 목록 작성
- [x] 컴포넌트 책임 정의
- [x] 컴포넌트 경계 명확화
- [x] `components.md` 생성

### Phase 2: 컴포넌트 메서드 정의
- [x] 각 컴포넌트의 주요 메서드 식별
- [x] 메서드 시그니처 정의 (입력/출력 타입)
- [x] 메서드 목적 및 책임 명시
- [x] `component-methods.md` 생성
- [x] 참고: 상세한 비즈니스 규칙은 Functional Design에서 정의

### Phase 3: 서비스 레이어 설계
- [x] 서비스 레이어 필요성 평가
- [x] 서비스 정의 및 책임 명시
- [x] 서비스 간 상호작용 패턴 정의
- [x] 오케스트레이션 로직 설계
- [x] `services.md` 생성

### Phase 4: 컴포넌트 의존성 분석
- [x] 컴포넌트 간 의존성 매트릭스 작성
- [x] 통신 패턴 정의 (동기/비동기, REST/SSE 등)
- [x] 데이터 흐름 다이어그램 작성
- [x] 순환 의존성 확인 및 해결
- [x] `component-dependency.md` 생성

### Phase 5: 설계 검증
- [x] 모든 User Stories가 컴포넌트에 매핑되는지 확인
- [x] 컴포넌트 책임이 명확하고 중복되지 않는지 확인
- [x] 의존성이 단방향이고 관리 가능한지 확인
- [x] 설계 일관성 검증

---

모든 질문에 답변하신 후 "완료" 또는 "done"이라고 말씀해주세요.
