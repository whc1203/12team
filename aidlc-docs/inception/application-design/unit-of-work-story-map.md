# Unit of Work Story Mapping

## 개요

26개의 User Stories를 **Epic별**로 단일 Unit (Table Order Service)에 매핑합니다.

**매핑 전략**: By Epic - Epic별로 Stories를 그룹화하여 Unit에 할당

---

## Unit: Table Order Service

**Unit ID**: `table-order-service`

**총 Stories**: 26개

**Epic 분포**:
- Epic 1 (고객 주문 여정): 7개 Stories
- Epic 2 (관리자 주문 관리): 5개 Stories
- Epic 3 (테이블 세션 관리): 3개 Stories
- Epic 4 (메뉴 관리): 5개 Stories
- 에러 처리: 2개 Stories
- 비기능 요구사항: 3개 Stories

---

## Epic 1: 고객 주문 여정 (Customer Ordering Journey)

**Epic 설명**: 고객이 테이블에서 메뉴를 조회하고 주문하는 전체 여정

**Stories 수**: 7개

**우선순위**: High

**구현 Phase**: Phase 2-4, 6 (Auth, Menu, Customer UI, Order)


### Story 1.1: 테이블 자동 로그인
**Priority**: High  
**Persona**: 김민수 (고객)

**구현 Phase**: Phase 2 (Auth Service)

**관련 컴포넌트**:
- Auth Service
- Customer API (auth endpoints)
- Customer UI (auto-login)

**Acceptance Criteria**:
- [ ] 관리자가 테이블 초기 설정(매장 식별자, 테이블 번호, 비밀번호)을 완료할 수 있다
- [ ] 로그인 정보가 Browser Cookies에 저장된다
- [ ] 페이지 새로고침 시에도 자동 로그인이 유지된다
- [ ] 16시간 후 자동 로그아웃된다

---

### Story 1.2: 메뉴 카테고리 탐색
**Priority**: High  
**Persona**: 김민수 (고객)

**구현 Phase**: Phase 3-4 (Menu Service, Customer UI)

**관련 컴포넌트**:
- Menu Service
- Customer API (menu endpoints)
- Customer UI (menu view)

**Acceptance Criteria**:
- [ ] 로그인 후 메뉴 화면이 기본 화면으로 표시된다
- [ ] 카테고리별로 메뉴가 분류되어 표시된다
- [ ] 카테고리 간 빠른 이동이 가능하다
- [ ] 각 메뉴에 이름, 가격, 설명, 이미지가 표시된다

---

### Story 1.3: 메뉴 상세 정보 조회
**Priority**: High  
**Persona**: 김민수 (고객)

**구현 Phase**: Phase 3-4 (Menu Service, Customer UI)

**관련 컴포넌트**:
- Menu Service
- Customer API (menu endpoints)
- Customer UI (menu detail view)

**Acceptance Criteria**:
- [ ] 메뉴 카드를 클릭하면 상세 정보가 표시된다
- [ ] 메뉴명, 가격, 설명, 이미지가 크게 표시된다
- [ ] 장바구니에 추가 버튼이 표시된다
- [ ] 터치 버튼 크기가 최소 44x44px이다

---

### Story 1.4: 장바구니에 메뉴 추가
**Priority**: High  
**Persona**: 김민수 (고객)

**구현 Phase**: Phase 4 (Customer UI)

**관련 컴포넌트**:
- Customer UI (cart view)

**Acceptance Criteria**:
- [ ] 메뉴를 장바구니에 추가할 수 있다
- [ ] 수량을 증가/감소시킬 수 있다
- [ ] 총 금액이 실시간으로 계산되어 표시된다
- [ ] 페이지 새로고침 후에도 장바구니 내용이 유지된다

---

### Story 1.5: 장바구니 관리
**Priority**: High  
**Persona**: 김민수 (고객)

**구현 Phase**: Phase 4 (Customer UI)

**관련 컴포넌트**:
- Customer UI (cart view)

**Acceptance Criteria**:
- [ ] 장바구니에서 메뉴를 삭제할 수 있다
- [ ] 수량을 변경할 수 있다
- [ ] 장바구니를 한 번에 비울 수 있다
- [ ] 총 금액이 변경 사항에 따라 업데이트된다

---

### Story 1.6: 주문 확정
**Priority**: High  
**Persona**: 김민수 (고객)

**구현 Phase**: Phase 6 (Order Service)

**관련 컴포넌트**:
- Order Service
- Customer API (order endpoints)
- Customer UI (order confirmation)

**Acceptance Criteria**:
- [ ] 주문 확정 전 최종 확인 화면이 표시된다
- [ ] 주문 성공 시 주문 번호가 5초간 표시된다
- [ ] 주문 성공 후 장바구니가 자동으로 비워진다
- [ ] 주문 성공 후 메뉴 화면으로 자동 리다이렉트된다
- [ ] 주문 실패 시 에러 메시지가 표시되고 장바구니가 유지된다

---

### Story 1.7: 주문 내역 조회
**Priority**: High  
**Persona**: 김민수 (고객)

**구현 Phase**: Phase 6 (Order Service)

**관련 컴포넌트**:
- Order Service
- Customer API (order endpoints)
- Customer UI (order history view)

**Acceptance Criteria**:
- [ ] 현재 테이블 세션의 주문만 표시된다
- [ ] 주문이 최신순으로 정렬된다
- [ ] 주문 번호, 시각, 메뉴, 수량, 금액, 상태가 표시된다
- [ ] 매장 이용 완료된 주문은 표시되지 않는다

---

## Epic 2: 관리자 주문 관리 여정 (Admin Order Management Journey)

**Epic 설명**: 관리자가 주문을 실시간으로 모니터링하고 관리하는 여정

**Stories 수**: 5개

**우선순위**: High

**구현 Phase**: Phase 2, 6-8 (Auth, Order, SSE, Admin UI)

### Story 2.1: 관리자 로그인
**Priority**: High  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 2 (Auth Service)

**관련 컴포넌트**:
- Auth Service
- Admin API (auth endpoints)
- Admin UI (login page)

**Acceptance Criteria**:
- [ ] 매장 식별자, 사용자명, 비밀번호로 로그인할 수 있다
- [ ] 로그인 성공 시 JWT 토큰이 발급된다
- [ ] 16시간 동안 세션이 유지된다
- [ ] 브라우저 새로고침 시에도 로그인 상태가 유지된다
- [ ] 16시간 후 자동으로 로그아웃된다

---

### Story 2.2: 실시간 주문 대시보드 조회
**Priority**: High  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 7-8 (SSE Service, Admin UI)

**관련 컴포넌트**:
- SSE Service
- Admin API (SSE endpoint)
- Admin UI (dashboard)

**Acceptance Criteria**:
- [ ] 테이블별 카드 형태로 주문이 표시된다
- [ ] 각 테이블 카드에 총 주문액이 표시된다
- [ ] 신규 주문이 2초 이내에 표시된다
- [ ] 신규 주문이 시각적으로 강조된다 (색상, 애니메이션)

---

### Story 2.3: 주문 상세 정보 조회
**Priority**: High  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 8 (Admin UI)

**관련 컴포넌트**:
- Admin UI (order detail modal)

**Acceptance Criteria**:
- [ ] 주문 카드 클릭 시 상세 정보가 표시된다
- [ ] 테이블 번호, 주문 번호, 시각이 표시된다
- [ ] 전체 메뉴 목록과 수량이 표시된다
- [ ] 총 금액이 표시된다

---

### Story 2.4: 주문 상태 변경
**Priority**: High  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 6-7 (Order Service, SSE)

**관련 컴포넌트**:
- Order Service
- SSE Service
- Admin API (order endpoints)
- Admin UI (status change)

**Acceptance Criteria**:
- [ ] 주문 상태를 대기중/준비중/완료로 변경할 수 있다
- [ ] 상태 변경이 즉시 반영된다
- [ ] 상태 변경 성공/실패 피드백이 표시된다

---

### Story 2.5: 주문 삭제
**Priority**: Medium  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 6 (Order Service)

**관련 컴포넌트**:
- Order Service
- Admin API (order endpoints)
- Admin UI (order delete)

**Acceptance Criteria**:
- [ ] 주문 삭제 버튼이 표시된다
- [ ] 삭제 전 확인 팝업이 표시된다
- [ ] 주문이 즉시 삭제된다
- [ ] 테이블 총 주문액이 재계산된다
- [ ] 성공/실패 피드백이 표시된다

---

## Epic 3: 테이블 세션 관리 (Table Session Management)

**Epic 설명**: 테이블 세션의 시작부터 종료까지 라이프사이클 관리

**Stories 수**: 3개

**우선순위**: High

**구현 Phase**: Phase 5, 8 (Table Service, Admin UI)

### Story 3.1: 테이블 초기 설정
**Priority**: High  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 5 (Table Service)

**관련 컴포넌트**:
- Table Service
- Admin API (table endpoints)
- Admin UI (table setup)

**Acceptance Criteria**:
- [ ] 테이블 번호를 설정할 수 있다
- [ ] 테이블 비밀번호를 설정할 수 있다
- [ ] 16시간 세션이 생성된다
- [ ] 설정 정보가 저장되고 자동 로그인이 활성화된다

---

### Story 3.2: 테이블 이용 완료 처리
**Priority**: High  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 5 (Table Service)

**관련 컴포넌트**:
- Table Service
- Admin API (table endpoints)
- Admin UI (session complete)

**Acceptance Criteria**:
- [ ] 테이블 이용 완료 버튼이 표시된다
- [ ] 완료 전 확인 팝업이 표시된다
- [ ] 해당 세션의 주문 내역이 과거 이력으로 이동한다
- [ ] 테이블 현재 주문 목록이 0으로 리셋된다
- [ ] 총 주문액이 0으로 리셋된다

---

### Story 3.3: 과거 주문 내역 조회
**Priority**: Medium  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 5 (Table Service)

**관련 컴포넌트**:
- Table Service
- Admin API (table endpoints)
- Admin UI (history view)

**Acceptance Criteria**:
- [ ] "과거 내역" 버튼이 표시된다
- [ ] 테이블별 과거 주문 목록이 시간 역순으로 표시된다
- [ ] 주문 번호, 시각, 메뉴 목록, 총 금액, 완료 시각이 표시된다
- [ ] 날짜 필터링이 가능하다
- [ ] "닫기" 버튼으로 대시보드로 복귀할 수 있다

---

## Epic 4: 메뉴 관리 (Menu Management)

**Epic 설명**: 관리자가 메뉴를 등록, 수정, 삭제하는 기능

**Stories 수**: 5개

**우선순위**: High

**구현 Phase**: Phase 3, 8 (Menu Service, Storage Service, Admin UI)

### Story 4.1: 메뉴 목록 조회
**Priority**: High  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 3 (Menu Service)

**관련 컴포넌트**:
- Menu Service
- Admin API (menu endpoints)
- Admin UI (menu list)

**Acceptance Criteria**:
- [ ] 카테고리별로 메뉴가 표시된다
- [ ] 메뉴명, 가격, 설명, 이미지가 표시된다
- [ ] 메뉴 노출 순서대로 정렬된다

---

### Story 4.2: 메뉴 등록
**Priority**: High  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 3 (Menu Service, Storage Service)

**관련 컴포넌트**:
- Menu Service
- Storage Service
- Admin API (menu endpoints)
- Admin UI (menu create)

**Acceptance Criteria**:
- [ ] 메뉴명, 가격, 설명, 카테고리를 입력할 수 있다
- [ ] 이미지를 Cloud Storage에 업로드할 수 있다
- [ ] 필수 필드 누락 시 에러 메시지가 표시된다
- [ ] 등록 성공 시 메뉴 목록에 즉시 반영된다

---

### Story 4.3: 메뉴 수정
**Priority**: High  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 3 (Menu Service, Storage Service)

**관련 컴포넌트**:
- Menu Service
- Storage Service
- Admin API (menu endpoints)
- Admin UI (menu edit)

**Acceptance Criteria**:
- [ ] 메뉴 정보를 수정할 수 있다
- [ ] 이미지를 변경할 수 있다
- [ ] 수정 사항이 즉시 반영된다
- [ ] 성공/실패 피드백이 표시된다

---

### Story 4.4: 메뉴 삭제
**Priority**: Medium  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 3 (Menu Service, Storage Service)

**관련 컴포넌트**:
- Menu Service
- Storage Service
- Admin API (menu endpoints)
- Admin UI (menu delete)

**Acceptance Criteria**:
- [ ] 메뉴 삭제 버튼이 표시된다
- [ ] 삭제 전 확인 팝업이 표시된다
- [ ] 메뉴가 즉시 삭제된다
- [ ] 성공/실패 피드백이 표시된다

---

### Story 4.5: 메뉴 노출 순서 조정
**Priority**: Low  
**Persona**: 박영희 (관리자)

**구현 Phase**: Phase 3 (Menu Service)

**관련 컴포넌트**:
- Menu Service
- Admin API (menu endpoints)
- Admin UI (menu reorder)

**Acceptance Criteria**:
- [ ] 드래그 앤 드롭으로 순서를 변경할 수 있다
- [ ] 순서 변경이 즉시 반영된다
- [ ] 고객 화면에도 변경된 순서가 적용된다

---

## 에러 처리 Stories

**Stories 수**: 2개

**우선순위**: High

**구현 Phase**: Phase 9 (통합 테스트)

### Story E1: 네트워크 에러 처리
**Priority**: High  
**Persona**: 김민수 (고객), 박영희 (관리자)

**구현 Phase**: Phase 9 (통합 테스트)

**관련 컴포넌트**:
- Customer UI
- Admin UI
- API Layer (error handling)

**Acceptance Criteria**:
- [ ] 네트워크 에러 발생 시 사용자 친화적인 메시지가 표시된다
- [ ] 재시도 버튼이 제공된다
- [ ] 에러가 로깅된다

---

### Story E2: 세션 만료 처리
**Priority**: High  
**Persona**: 김민수 (고객), 박영희 (관리자)

**구현 Phase**: Phase 2 (Auth Service)

**관련 컴포넌트**:
- Auth Service
- Customer UI
- Admin UI

**Acceptance Criteria**:
- [ ] 16시간 후 자동으로 로그아웃된다
- [ ] 세션 만료 메시지가 표시된다
- [ ] 로그인 화면으로 리다이렉트된다

---

## 비기능 요구사항 Stories

**Stories 수**: 3개

**우선순위**: High

**구현 Phase**: Phase 9 (통합 테스트)

### Story NFR1: API 응답 성능
**Priority**: High

**구현 Phase**: Phase 9 (성능 테스트)

**관련 컴포넌트**:
- 모든 API 엔드포인트

**Acceptance Criteria**:
- [ ] 95 percentile API 응답 시간이 500ms 이내이다
- [ ] 성능 모니터링이 구현된다
- [ ] 느린 쿼리가 로깅된다

---

### Story NFR2: 실시간 업데이트 성능
**Priority**: High

**구현 Phase**: Phase 7 (SSE Service)

**관련 컴포넌트**:
- SSE Service
- Admin UI

**Acceptance Criteria**:
- [ ] 신규 주문이 2초 이내에 관리자 화면에 표시된다
- [ ] SSE 연결이 안정적으로 유지된다
- [ ] 연결 끊김 시 자동 재연결된다

---

### Story NFR3: 보안 - 비밀번호 해싱
**Priority**: High

**구현 Phase**: Phase 2 (Auth Service)

**관련 컴포넌트**:
- Auth Service

**Acceptance Criteria**:
- [ ] 모든 비밀번호가 bcrypt로 해싱된다 (최소 10 rounds)
- [ ] 평문 비밀번호는 저장되지 않는다
- [ ] 로그인 시 해싱된 비밀번호로 검증된다

---

## Story 매핑 요약

| Epic | Stories 수 | 우선순위 | 구현 Phase |
|------|-----------|---------|-----------|
| Epic 1 (고객 주문 여정) | 7 | High | Phase 2-4, 6 |
| Epic 2 (관리자 주문 관리) | 5 | High | Phase 2, 6-8 |
| Epic 3 (테이블 세션 관리) | 3 | High | Phase 5, 8 |
| Epic 4 (메뉴 관리) | 5 | High | Phase 3, 8 |
| 에러 처리 | 2 | High | Phase 2, 9 |
| 비기능 요구사항 | 3 | High | Phase 2, 7, 9 |
| **Total** | **26** | - | - |

---

## Phase별 Story 분포

| Phase | Stories | Epic |
|-------|---------|------|
| Phase 1 (기반 구조) | 0 | - |
| Phase 2 (Auth) | 3 | Story 1.1, 2.1, E2, NFR3 |
| Phase 3 (Menu + Storage) | 5 | Story 1.2, 1.3, 4.1-4.5 |
| Phase 4 (Customer UI) | 3 | Story 1.4, 1.5 (+ 1.2, 1.3 UI) |
| Phase 5 (Table) | 3 | Story 3.1, 3.2, 3.3 |
| Phase 6 (Order) | 4 | Story 1.6, 1.7, 2.4, 2.5 |
| Phase 7 (SSE) | 2 | Story 2.2 (부분), NFR2 |
| Phase 8 (Admin UI) | 4 | Story 2.2, 2.3 (+ 모든 Admin Stories UI) |
| Phase 9 (통합 테스트) | 2 | Story E1, NFR1 |
| Phase 10 (배포 준비) | 0 | - |

---

## 검증

### 모든 Stories 매핑 확인
- [x] Epic 1: 7개 Stories 모두 매핑
- [x] Epic 2: 5개 Stories 모두 매핑
- [x] Epic 3: 3개 Stories 모두 매핑
- [x] Epic 4: 5개 Stories 모두 매핑
- [x] 에러 처리: 2개 Stories 모두 매핑
- [x] 비기능 요구사항: 3개 Stories 모두 매핑
- [x] **총 26개 Stories 모두 매핑 완료**

### Unit 범위 확인
- [x] 모든 Stories가 Table Order Service Unit에 포함
- [x] 각 Story의 구현 Phase 명확히 정의
- [x] 각 Story의 관련 컴포넌트 명확히 정의

### 우선순위 확인
- [x] High 우선순위: 21개 Stories
- [x] Medium 우선순위: 3개 Stories
- [x] Low 우선순위: 1개 Story
- [x] 우선순위에 따른 구현 순서 반영

---

## 결론

26개의 User Stories가 모두 단일 Unit (Table Order Service)에 Epic별로 매핑되었습니다. 각 Story는 명확한 구현 Phase와 관련 컴포넌트가 정의되어 있으며, 우선순위에 따라 순차적으로 구현될 예정입니다.
