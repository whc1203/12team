# Unit of Work Plan

## 목적
테이블오더 서비스를 관리 가능한 작업 단위(Unit of Work)로 분해하고, 각 Unit의 책임과 의존성을 정의합니다.

---

## 분해 질문

아래 질문들에 답변하여 Unit of Work 분해 방향을 결정해주세요.

---

### Question 1: 시스템 분해 전략
Application Design에서 Monolithic Architecture를 선택하셨습니다. 개발 및 구현을 위한 작업 단위를 어떻게 구성하시겠습니까?

A) Single Unit - 전체 시스템을 하나의 Unit으로 구현 (Frontend + Backend 통합)
B) Two Units - Frontend와 Backend를 별도 Unit으로 분리
C) Three Units - Frontend, Backend, Infrastructure를 별도 Unit으로 분리
D) Multiple Units - 기능별로 더 세분화 (예: Auth, Order, Menu 등)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 2: Frontend 구현 우선순위
Frontend를 구현할 때 고객용과 관리자용 중 어느 것을 먼저 구현하시겠습니까?

A) Customer UI First - 고객용 인터페이스를 먼저 구현
B) Admin UI First - 관리자용 인터페이스를 먼저 구현
C) Parallel Development - 두 인터페이스를 동시에 개발
D) Integrated Development - 하나의 애플리케이션에서 두 인터페이스를 함께 개발
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 3: Backend API 구현 우선순위
Backend API를 구현할 때 고객용과 관리자용 중 어느 것을 먼저 구현하시겠습니까?

A) Customer API First - 고객용 API를 먼저 구현
B) Admin API First - 관리자용 API를 먼저 구현
C) Parallel Development - 두 API를 동시에 개발
D) Integrated Development - 하나의 API 서버에서 두 API를 함께 개발
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 4: Service Layer 구현 순서
Service Layer의 6개 Service (Auth, Order, Menu, Table, SSE, Storage)를 어떤 순서로 구현하시겠습니까?

A) Sequential - 의존성 순서대로 순차 구현 (Auth → Menu → Storage → Table → Order → SSE)
B) Parallel - 독립적인 Service들을 동시에 구현
C) Feature-based - 기능별로 필요한 Service들을 함께 구현
D) Core First - 핵심 Service (Auth, Order, Menu)를 먼저 구현 후 나머지 구현
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 5: Database 구현 전략
Database 스키마와 마이그레이션을 어떻게 구현하시겠습니까?

A) All at Once - 전체 스키마를 한 번에 구현
B) Incremental - 필요한 테이블부터 점진적으로 구현
C) Per Feature - 기능별로 필요한 테이블들을 함께 구현
D) Core First - 핵심 테이블 (Store, Table, Menu, Order)을 먼저 구현
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 6: 실시간 통신 (SSE) 구현 시점
SSE 실시간 통신 기능을 언제 구현하시겠습니까?

A) Early - 초기 단계에서 SSE 인프라 구축
B) Mid - 주문 관리 기능 구현 후 SSE 추가
C) Late - 기본 기능 완성 후 마지막에 SSE 추가
D) Parallel - 다른 기능과 동시에 SSE 구현
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 7: 테스트 전략
각 Unit의 테스트를 어떻게 구성하시겠습니까?

A) Per Unit - 각 Unit 완성 후 해당 Unit 테스트 작성
B) Test First (TDD) - 테스트를 먼저 작성하고 구현
C) End-to-End - 모든 Unit 완성 후 통합 테스트
D) Continuous - 개발과 동시에 테스트 작성
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 8: 코드 구조 (Greenfield)
Monolithic 애플리케이션의 코드 디렉토리 구조를 어떻게 구성하시겠습니까?

A) Layer-based - 레이어별로 디렉토리 분리 (api/, services/, models/)
B) Feature-based - 기능별로 디렉토리 분리 (auth/, order/, menu/)
C) Hybrid - 레이어와 기능을 혼합 (api/auth/, api/order/, services/auth/, services/order/)
D) Flat - 단순한 플랫 구조
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 9: 배포 모델
개발 완료 후 배포 방식을 어떻게 하시겠습니까?

A) Single Deployment - Frontend와 Backend를 하나의 배포 단위로
B) Separate Deployment - Frontend와 Backend를 별도로 배포
C) Containerized - Docker 컨테이너로 배포
D) Serverless - Serverless 아키텍처로 배포
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 10: Story 매핑 전략
26개의 User Stories를 Unit에 어떻게 매핑하시겠습니까?

A) By Epic - Epic별로 Stories를 Unit에 매핑
B) By User Type - 고객용/관리자용으로 Stories를 Unit에 매핑
C) By Technical Layer - Frontend/Backend/Database로 Stories를 Unit에 매핑
D) By Feature - 기능별로 Stories를 Unit에 매핑 (Auth, Order, Menu, Table)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 실행 계획

답변을 받은 후, 아래 단계를 순서대로 실행합니다.

### Phase 1: Unit 정의
- [x] 답변 분석 및 Unit 분해 전략 결정
- [x] Unit 목록 작성 (이름, 책임, 범위)
- [x] 각 Unit의 컴포넌트 매핑 (Application Design 참조)
- [x] 각 Unit의 Service 매핑 (Service Layer 참조)
- [x] `unit-of-work.md` 생성

### Phase 2: Unit 의존성 분석
- [x] Unit 간 의존성 매트릭스 작성
- [x] 구현 순서 결정 (의존성 기반)
- [x] 통합 지점 식별
- [x] `unit-of-work-dependency.md` 생성

### Phase 3: Story 매핑
- [x] 26개 User Stories를 Unit에 매핑
- [x] 각 Unit의 Story 목록 작성
- [x] Story 우선순위 확인
- [x] `unit-of-work-story-map.md` 생성

### Phase 4: 코드 구조 정의 (Greenfield)
- [x] 디렉토리 구조 정의
- [x] 파일 명명 규칙 정의
- [x] 모듈 구조 정의
- [x] `unit-of-work.md`에 코드 구조 추가

### Phase 5: 검증
- [x] 모든 Stories가 Unit에 매핑되었는지 확인
- [x] Unit 간 의존성이 순환하지 않는지 확인
- [x] 각 Unit의 범위가 명확한지 확인
- [x] 구현 가능성 검증

---

모든 질문에 답변하신 후 "완료" 또는 "done"이라고 말씀해주세요.
