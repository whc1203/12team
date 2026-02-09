# NFR Requirements Plan - Table Order Service

## 목적
Table Order Service의 비기능 요구사항(NFR)을 평가하고 기술 스택을 결정합니다.

---

## NFR 평가 질문

아래 질문들에 답변하여 NFR 요구사항과 기술 스택을 결정해주세요.

---

## 1. 확장성 요구사항 (Scalability Requirements)

### Question 1.1: 예상 사용자 수
서비스 출시 초기 및 향후 예상되는 동시 사용자 수는 어느 정도인가요?

A) Small - 동시 사용자 50명 이하 (소규모 매장 1-2개)
B) Medium - 동시 사용자 50-200명 (중규모 매장 5-10개)
C) Large - 동시 사용자 200-1000명 (대규모 체인 20-50개)
D) Very Large - 동시 사용자 1000명 이상 (전국 체인 100개 이상)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 1.2: 성장 예상
향후 1-2년 내 사용자 증가율은 어느 정도로 예상하시나요?

A) Stable - 안정적 (증가율 10% 이하)
B) Moderate Growth - 완만한 성장 (증가율 10-50%)
C) Rapid Growth - 빠른 성장 (증가율 50-200%)
D) Explosive Growth - 폭발적 성장 (증가율 200% 이상)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 1.3: 수평 확장 필요성
서버 수평 확장(Scale-out)이 필요한가요?

A) No - 단일 서버로 충분
B) Future - 향후 필요할 수 있음 (현재는 단일 서버)
C) Yes - 초기부터 수평 확장 고려 필요
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 2. 성능 요구사항 (Performance Requirements)

### Question 2.1: API 응답 시간 목표
API 응답 시간 목표는 어느 정도인가요?

A) Relaxed - 1초 이내 (95 percentile)
B) Standard - 500ms 이내 (95 percentile)
C) Fast - 200ms 이내 (95 percentile)
D) Very Fast - 100ms 이내 (95 percentile)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 2.2: 데이터베이스 성능
데이터베이스 쿼리 성능 요구사항은 어떻게 되나요?

A) Basic - 기본 인덱싱만 (복잡한 쿼리 없음)
B) Optimized - 쿼리 최적화 필요 (인덱싱, 캐싱)
C) High Performance - 고성능 필요 (읽기 복제본, 샤딩 고려)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 2.3: 실시간 업데이트 성능
SSE 실시간 업데이트의 지연 시간 목표는 어느 정도인가요?

A) Relaxed - 5초 이내
B) Standard - 2초 이내
C) Fast - 1초 이내
D) Real-time - 500ms 이내
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 3. 가용성 요구사항 (Availability Requirements)

### Question 3.1: 서비스 가동 시간 목표
서비스 가동 시간(Uptime) 목표는 어느 정도인가요?

A) Basic - 95% (연간 다운타임 약 18일)
B) Standard - 99% (연간 다운타임 약 3.65일)
C) High - 99.9% (연간 다운타임 약 8.76시간)
D) Very High - 99.99% (연간 다운타임 약 52분)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 3.2: 재해 복구 계획
재해 복구(Disaster Recovery) 계획이 필요한가요?

A) No - 재해 복구 계획 불필요 (수동 복구)
B) Basic - 기본 백업만 (일일 백업, 수동 복구)
C) Standard - 자동 백업 + 복구 절차 (RTO: 4-8시간)
D) Advanced - 자동 백업 + 빠른 복구 (RTO: 1시간 이내)
E) Other (please describe after [Answer]: tag below)

[Answer]: A

**If C or D, please specify**:
- RTO (Recovery Time Objective): [Answer]: 
- RPO (Recovery Point Objective): [Answer]: 

---

### Question 3.3: 장애 조치 (Failover)
자동 장애 조치(Failover)가 필요한가요?

A) No - 수동 장애 조치
B) Basic - 기본 헬스 체크 + 수동 전환
C) Automatic - 자동 장애 조치 (로드 밸런서)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 4. 보안 요구사항 (Security Requirements)

### Question 4.1: 데이터 암호화
데이터 암호화 요구사항은 어떻게 되나요?

A) Basic - 전송 중 암호화만 (HTTPS)
B) Standard - 전송 중 + 저장 시 암호화 (민감 데이터)
C) Advanced - 전송 중 + 저장 시 + 애플리케이션 레벨 암호화
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 4.2: 인증 및 권한 관리
인증 및 권한 관리 요구사항은 어떻게 되나요?

A) Basic - JWT 토큰 기반 인증
B) Standard - JWT + Role-based Access Control (RBAC)
C) Advanced - OAuth2/OIDC + 세밀한 권한 관리
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 4.3: 규정 준수 (Compliance)
준수해야 할 규정이나 표준이 있나요?

A) None - 특별한 규정 없음
B) GDPR - 개인정보 보호 규정 (유럽)
C) CCPA - 캘리포니아 소비자 프라이버시법
D) PCI DSS - 결제 카드 산업 데이터 보안 표준
E) HIPAA - 의료 정보 보호법
F) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 4.4: 보안 감사 로깅
보안 감사 로깅이 필요한가요?

A) No - 기본 로깅만
B) Basic - 인증/권한 이벤트 로깅
C) Comprehensive - 모든 보안 관련 이벤트 로깅 + 감사 추적
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 5. 기술 스택 선택 (Tech Stack Selection)

### Question 5.1: Backend 프레임워크
Backend 프레임워크 선호도는 어떻게 되나요?

A) Flask - 경량 Python 프레임워크
B) FastAPI - 현대적 Python 프레임워크 (비동기, 자동 문서화)
C) Django - 풀스택 Python 프레임워크
D) Node.js (Express) - JavaScript 프레임워크
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 5.2: Frontend 프레임워크
Frontend 프레임워크 선호도는 어떻게 되나요?

A) React - 컴포넌트 기반 라이브러리
B) Vue.js - 프로그레시브 프레임워크
C) Angular - 풀스택 프레임워크
D) Svelte - 컴파일 기반 프레임워크
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 5.3: 데이터베이스
데이터베이스 선호도는 어떻게 되나요?

A) PostgreSQL - 오픈소스 관계형 DB (고급 기능)
B) MySQL - 오픈소스 관계형 DB (널리 사용)
C) SQLite - 경량 파일 기반 DB (개발/테스트용)
D) MongoDB - NoSQL 문서 DB
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 5.4: 클라우드 플랫폼
클라우드 플랫폼 선호도는 어떻게 되나요?

A) AWS - Amazon Web Services
B) Azure - Microsoft Azure
C) GCP - Google Cloud Platform
D) On-Premise - 자체 서버
E) Hybrid - 클라우드 + 온프레미스
F) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 5.5: 컨테이너화
컨테이너화(Docker) 및 오케스트레이션이 필요한가요?

A) No - 전통적 배포 방식
B) Docker Only - Docker 컨테이너만 사용
C) Docker + Docker Compose - 로컬 개발 및 소규모 배포
D) Kubernetes - 대규모 오케스트레이션
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 5.6: CI/CD
CI/CD 파이프라인이 필요한가요?

A) No - 수동 배포
B) Basic - 기본 자동화 (GitHub Actions, GitLab CI)
C) Advanced - 완전 자동화 + 테스트 + 배포 (Jenkins, CircleCI)
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## 6. 신뢰성 요구사항 (Reliability Requirements)

### Question 6.1: 모니터링 및 알림
모니터링 및 알림 요구사항은 어떻게 되나요?

A) Basic - 기본 로깅만
B) Standard - 로깅 + 기본 모니터링 (CPU, 메모리)
C) Advanced - 로깅 + 상세 모니터링 + 알림 (Prometheus, Grafana)
D) Enterprise - APM + 분산 추적 + 알림 (New Relic, Datadog)
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 6.2: 에러 추적
에러 추적 및 디버깅 도구가 필요한가요?

A) No - 기본 로깅만
B) Basic - 에러 로깅 + 스택 트레이스
C) Advanced - 에러 추적 도구 (Sentry, Rollbar)
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 6.3: 로그 보관 기간
로그 보관 기간은 어느 정도인가요?

A) Short - 7일
B) Standard - 30일
C) Long - 90일
D) Very Long - 1년 이상
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 7. 유지보수성 요구사항 (Maintainability Requirements)

### Question 7.1: 코드 품질 도구
코드 품질 도구가 필요한가요?

A) No - 수동 코드 리뷰만
B) Basic - Linter (ESLint, Pylint)
C) Standard - Linter + Formatter (Prettier, Black)
D) Advanced - Linter + Formatter + Static Analysis (SonarQube)
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 7.2: 테스트 커버리지 목표
테스트 커버리지 목표는 어느 정도인가요?

A) Low - 50% 이하
B) Standard - 50-70%
C) High - 70-90%
D) Very High - 90% 이상
E) Other (please describe after [Answer]: tag below)

[Answer]: C

---

### Question 7.3: API 문서화
API 문서화 요구사항은 어떻게 되나요?

A) Basic - README 파일만
B) Standard - OpenAPI/Swagger 자동 생성
C) Advanced - OpenAPI + 예제 + 튜토리얼
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 8. 사용성 요구사항 (Usability Requirements)

### Question 8.1: 접근성 (Accessibility)
접근성 요구사항은 어떻게 되나요?

A) Basic - 기본 HTML 시맨틱만
B) Standard - WCAG 2.1 Level A
C) Advanced - WCAG 2.1 Level AA
D) Enterprise - WCAG 2.1 Level AAA
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 8.2: 다국어 지원
다국어 지원이 필요한가요?

A) No - 한국어만
B) Basic - 한국어 + 영어
C) Multiple - 3개 이상 언어
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 8.3: 반응형 디자인
반응형 디자인 요구사항은 어떻게 되나요?

A) Mobile Only - 모바일만 지원
B) Desktop Only - 데스크톱만 지원
C) Responsive - 모바일 + 태블릿 + 데스크톱
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## 실행 계획

답변을 받은 후, 아래 단계를 순서대로 실행합니다.

### Phase 1: NFR 요구사항 분석
- [x] 답변 분석
- [x] 확장성 요구사항 정리
- [x] 성능 요구사항 정리
- [x] 가용성 요구사항 정리
- [x] 보안 요구사항 정리
- [x] 신뢰성 요구사항 정리
- [x] 유지보수성 요구사항 정리
- [x] 사용성 요구사항 정리

### Phase 2: 기술 스택 결정
- [x] Backend 프레임워크 선택 및 근거
- [x] Frontend 프레임워크 선택 및 근거
- [x] 데이터베이스 선택 및 근거
- [x] 클라우드 플랫폼 선택 및 근거
- [x] 컨테이너화 전략 결정
- [x] CI/CD 전략 결정
- [x] 모니터링 도구 선택
- [x] 기타 도구 및 라이브러리 선택

### Phase 3: 아티팩트 생성
- [x] `nfr-requirements.md` 생성
- [x] `tech-stack-decisions.md` 생성

### Phase 4: 검증
- [x] NFR 요구사항이 Functional Design과 일치하는지 확인
- [x] 기술 스택이 NFR 요구사항을 충족하는지 확인
- [x] 기술 스택 간 호환성 확인

---

모든 질문에 답변하신 후 "완료" 또는 "done"이라고 말씀해주세요.
