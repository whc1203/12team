# Requirements Verification Questions

요구사항을 명확히 하기 위한 질문들입니다. 각 질문에 대해 [Answer]: 태그 뒤에 선택한 옵션의 문자(A, B, C 등)를 입력해주세요.

---

## Question 1
테이블오더 서비스의 기술 스택을 어떻게 구성하시겠습니까?

A) Frontend: React/Vue/Angular, Backend: Node.js/Express, Database: PostgreSQL/MySQL
B) Frontend: React/Vue/Angular, Backend: Python/Django/Flask, Database: PostgreSQL/MySQL
C) Frontend: React/Vue/Angular, Backend: Java/Spring Boot, Database: PostgreSQL/MySQL
D) Full-stack framework (Next.js, Nuxt.js 등)
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Question 2
데이터베이스는 어떤 유형을 선호하시나요?

A) Relational Database (PostgreSQL, MySQL)
B) NoSQL Document Database (MongoDB, DynamoDB)
C) NoSQL Key-Value Store (Redis 메인 저장소로 사용)
D) Hybrid (Relational + NoSQL 조합)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 3
배포 환경은 어디를 목표로 하시나요?

A) Cloud Platform (AWS, Azure, GCP)
B) On-premises 서버
C) Containerized (Docker + Kubernetes)
D) Serverless Architecture
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 4
실시간 주문 업데이트를 위한 통신 방식은 무엇을 선호하시나요?

A) Server-Sent Events (SSE) - 요구사항에 명시됨
B) WebSocket
C) Long Polling
D) 실시간 업데이트 불필요 (주기적 polling만)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 5
인증 및 세션 관리 방식은 어떻게 구현하시겠습니까?

A) JWT (JSON Web Token) - 요구사항에 명시됨
B) Session-based (서버 세션 저장소 사용)
C) OAuth 2.0
D) Hybrid (JWT + Session)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 6
메뉴 이미지는 어떻게 관리하시겠습니까?

A) 외부 이미지 URL만 저장 (이미지 업로드 기능 없음)
B) 클라우드 스토리지 (S3, Cloud Storage 등)
C) 로컬 파일 시스템
D) CDN 연동
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Question 7
테이블 태블릿의 자동 로그인 정보는 어디에 저장하시겠습니까?

A) Browser LocalStorage
B) Browser SessionStorage
C) Browser Cookies
D) IndexedDB
E) Other (please describe after [Answer]: tag below)

[Answer]: C

---

## Question 8
관리자 대시보드에서 테이블 수는 어느 정도를 예상하시나요?

A) 소규모 (1-10개 테이블)
B) 중규모 (11-30개 테이블)
C) 대규모 (31-50개 테이블)
D) 초대규모 (51개 이상)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 9
주문 상태 변경 권한은 누가 가지나요?

A) 관리자만 (매장 운영자)
B) 관리자 + 주방 직원 (별도 역할)
C) 자동화 (시간 기반 또는 규칙 기반)
D) 관리자 + 자동화 조합
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 10
메뉴 관리 기능의 우선순위는 어떻게 되나요?

A) MVP에 필수 포함 (관리자가 직접 메뉴 등록/수정/삭제)
B) MVP 이후 추가 (초기에는 데이터베이스 직접 입력)
C) 외부 시스템 연동 (POS 등)
D) 간단한 CRUD만 MVP에 포함
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 11
고객용 UI의 반응형 디자인 범위는?

A) 태블릿 전용 (고정 해상도)
B) 태블릿 + 모바일 (반응형)
C) 태블릿 + 모바일 + 데스크톱 (완전 반응형)
D) 모바일 우선 (Mobile-first)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 12
에러 처리 및 로깅 전략은?

A) 기본 console.log + 간단한 에러 메시지
B) 구조화된 로깅 (Winston, Pino 등)
C) 중앙 집중식 로깅 (ELK, CloudWatch 등)
D) 에러 추적 서비스 (Sentry, Rollbar 등)
E) Other (please describe after [Answer]: tag below)

[Answer]: C

---

## Question 13
테스트 전략은 어떻게 하시겠습니까?

A) Unit Test만 (Jest, Mocha 등)
B) Unit Test + Integration Test
C) Unit Test + Integration Test + E2E Test
D) 테스트 최소화 (MVP 단계에서는 수동 테스트)
E) Other (please describe after [Answer]: tag below)

[Answer]: C

---

## Question 14
API 문서화 방식은?

A) OpenAPI/Swagger
B) Postman Collection
C) 수동 문서 (Markdown)
D) 코드 주석만
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 15
개발 우선순위는 어떻게 되나요?

A) 고객용 기능 우선 (주문 플로우)
B) 관리자용 기능 우선 (주문 관리)
C) 병렬 개발 (Frontend/Backend 동시)
D) Backend API 우선, Frontend 나중
E) Other (please describe after [Answer]: tag below)

[Answer]: C

---

모든 질문에 답변하신 후 "완료" 또는 "done"이라고 말씀해주세요.
