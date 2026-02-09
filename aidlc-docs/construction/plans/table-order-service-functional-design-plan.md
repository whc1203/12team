# Functional Design Plan - Table Order Service

## 목적
Table Order Service의 상세 비즈니스 로직, 도메인 모델, 비즈니스 규칙을 설계합니다.

---

## 설계 질문

아래 질문들에 답변하여 Functional Design 방향을 결정해주세요.

---

## 1. 도메인 모델 (Domain Model)

### Question 1.1: 주문 번호 생성 규칙
주문 번호를 어떤 형식으로 생성하시겠습니까?

A) Sequential Number - 순차 번호 (1, 2, 3, ...)
B) Date-based - 날짜 기반 (20260209-001, 20260209-002, ...)
C) UUID - 고유 식별자 (550e8400-e29b-41d4-a716-446655440000)
D) Custom Format - 커스텀 형식 (예: T001-20260209-001)
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 1.2: 메뉴 카테고리 계층 구조
메뉴 카테고리가 계층 구조를 가지나요? (예: 음료 > 커피 > 아메리카노)

A) Flat - 단일 레벨 카테고리만 (음료, 식사, 디저트)
B) Two-Level - 2단계 계층 (음료 > 커피, 음료 > 주스)
C) Multi-Level - 다단계 계층 (음료 > 커피 > 핫커피 > 아메리카노)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 1.3: 테이블 세션 식별
테이블 세션을 어떻게 식별하시겠습니까?

A) Session ID Only - 세션 ID만 사용
B) Session ID + Start Time - 세션 ID와 시작 시간 조합
C) Table ID + Date - 테이블 ID와 날짜 조합
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## 2. 비즈니스 로직 (Business Logic)

### Question 2.1: 주문 생성 시 메뉴 재고 확인
주문 생성 시 메뉴 재고를 확인하나요?

A) No Stock Check - 재고 확인 안 함 (무제한 주문 가능)
B) Simple Stock Check - 간단한 재고 확인 (품절 여부만)
C) Detailed Stock Check - 상세 재고 확인 (수량 추적)
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 2.2: 동시 주문 처리
여러 고객이 동시에 주문할 때 어떻게 처리하나요?

A) No Concurrency Control - 동시성 제어 없음
B) Optimistic Locking - 낙관적 잠금 (버전 관리)
C) Pessimistic Locking - 비관적 잠금 (트랜잭션 잠금)
D) Queue-based - 큐 기반 순차 처리
E) Other (please describe after [Answer]: tag below)

[Answer]: C

---

### Question 2.3: 주문 취소 규칙
주문을 취소할 수 있는 조건은 무엇인가요?

A) No Cancellation - 주문 취소 불가 (관리자만 삭제 가능)
B) Before Preparation - 준비 전 상태에서만 취소 가능
C) Anytime - 언제든지 취소 가능
D) Time-based - 주문 후 N분 이내만 취소 가능
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 2.4: 장바구니 유효 기간
장바구니에 담긴 메뉴의 유효 기간은 어떻게 되나요?

A) No Expiration - 만료 없음 (세션 종료까지 유지)
B) Time-based - 시간 기반 만료 (예: 30분)
C) Session-based - 세션 종료 시 자동 삭제
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## 3. 비즈니스 규칙 (Business Rules)

### Question 3.1: 최소/최대 주문 금액
주문 시 최소 또는 최대 금액 제한이 있나요?

A) No Limit - 제한 없음
B) Minimum Only - 최소 금액만 (예: 5,000원 이상)
C) Maximum Only - 최대 금액만 (예: 500,000원 이하)
D) Both - 최소 및 최대 금액 모두
E) Other (please describe after [Answer]: tag below)

[Answer]: A

**If B, C, or D, please specify amounts**:
- Minimum amount: [Answer]: 
- Maximum amount: [Answer]: 

---

### Question 3.2: 메뉴 가격 변경 시 기존 주문 처리
메뉴 가격이 변경되면 이미 생성된 주문의 가격은 어떻게 되나요?

A) Keep Original - 주문 시점 가격 유지 (OrderItem에 snapshot 저장)
B) Update to New - 새 가격으로 업데이트
C) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 3.3: 테이블 세션 자동 종료
테이블 세션이 자동으로 종료되는 조건이 있나요?

A) Manual Only - 관리자가 수동으로만 종료
B) Time-based - 일정 시간 후 자동 종료 (예: 16시간)
C) Inactivity-based - 비활동 시간 후 자동 종료 (예: 2시간 활동 없으면)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 3.4: 메뉴 삭제 시 기존 주문 처리
메뉴가 삭제되면 해당 메뉴가 포함된 기존 주문은 어떻게 되나요?

A) Keep Order - 주문 유지 (메뉴명 snapshot으로 보존)
B) Mark as Deleted - 삭제된 메뉴로 표시
C) Prevent Deletion - 주문이 있으면 메뉴 삭제 불가
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 4. 데이터 검증 (Data Validation)

### Question 4.1: 메뉴 가격 범위
메뉴 가격의 유효 범위는 어떻게 되나요?

A) Positive Only - 양수만 (> 0)
B) Non-negative - 0 이상 (>= 0, 무료 메뉴 허용)
C) Custom Range - 커스텀 범위 (예: 1,000원 ~ 100,000원)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

**If C, please specify range**:
- Minimum price: [Answer]: 
- Maximum price: [Answer]: 

---

### Question 4.2: 주문 수량 제한
한 번에 주문할 수 있는 메뉴 수량 제한이 있나요?

A) No Limit - 제한 없음
B) Per Item - 메뉴당 최대 수량 (예: 메뉴당 최대 10개)
C) Per Order - 주문당 총 수량 (예: 주문당 최대 50개)
D) Both - 메뉴당 및 주문당 모두 제한
E) Other (please describe after [Answer]: tag below)

[Answer]: A

**If B, C, or D, please specify limits**:
- Max quantity per item: [Answer]: 
- Max total quantity per order: [Answer]: 

---

### Question 4.3: 테이블 번호 형식
테이블 번호의 형식은 어떻게 되나요?

A) Numeric Only - 숫자만 (1, 2, 3, ...)
B) Alphanumeric - 영숫자 (A1, B2, VIP1, ...)
C) Custom Format - 커스텀 형식 (예: FLOOR1-TABLE01)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 5. 상태 관리 (State Management)

### Question 5.1: 주문 상태 전이 규칙
주문 상태가 변경될 수 있는 순서는 무엇인가요?

A) Linear - 선형 전이만 (대기중 → 준비중 → 완료)
B) Flexible - 유연한 전이 (어떤 상태에서든 다른 상태로 변경 가능)
C) Custom Rules - 커스텀 규칙 (특정 전이만 허용)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

**If C, please specify allowed transitions**:
[Answer]: 

---

### Question 5.2: 주문 상태 변경 권한
누가 주문 상태를 변경할 수 있나요?

A) Admin Only - 관리자만
B) System Auto - 시스템 자동 변경 (시간 기반 등)
C) Both - 관리자 수동 + 시스템 자동
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 6. 에러 처리 (Error Handling)

### Question 6.1: 주문 생성 실패 시 처리
주문 생성이 실패하면 어떻게 처리하나요?

A) Rollback Only - 트랜잭션 롤백만
B) Rollback + Notification - 롤백 + 사용자 알림
C) Retry - 자동 재시도 (N회)
D) Queue for Later - 큐에 저장 후 나중에 재시도
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 6.2: 결제 정보 없음 처리
이 시스템은 결제 기능이 없습니다. 주문 완료 후 결제는 어떻게 처리되나요?

A) Offline Payment - 오프라인 결제 (현금, 카드 등)
B) External System - 외부 결제 시스템 연동 (향후 확장)
C) No Payment Tracking - 결제 추적 안 함 (주문만 관리)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 7. 통합 및 외부 시스템 (Integration)

### Question 7.1: 이미지 업로드 실패 시 처리
메뉴 이미지 업로드가 실패하면 어떻게 처리하나요?

A) Fail Menu Creation - 메뉴 생성 실패
B) Create Without Image - 이미지 없이 메뉴 생성
C) Retry Upload - 업로드 재시도 (N회)
D) Default Image - 기본 이미지 사용
E) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 7.2: SSE 연결 끊김 시 처리
SSE 연결이 끊기면 어떻게 처리하나요?

A) Auto Reconnect - 자동 재연결
B) Manual Reconnect - 사용자가 수동으로 재연결
C) Polling Fallback - 폴링 방식으로 전환
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## 실행 계획

답변을 받은 후, 아래 단계를 순서대로 실행합니다.

### Phase 1: 도메인 엔티티 설계
- [x] 답변 분석
- [x] 엔티티 목록 작성 (Store, Admin, Table, TableSession, MenuCategory, MenuItem, Order, OrderItem, OrderHistory)
- [x] 엔티티 속성 정의
- [x] 엔티티 관계 정의 (1:1, 1:N, N:M)
- [x] ERD 다이어그램 작성
- [x] `domain-entities.md` 생성

### Phase 2: 비즈니스 로직 모델 설계
- [x] 주요 비즈니스 프로세스 식별
- [x] 프로세스별 흐름도 작성
- [x] 데이터 변환 로직 정의
- [x] 상태 전이 다이어그램 작성
- [x] `business-logic-model.md` 생성

### Phase 3: 비즈니스 규칙 정의
- [x] 검증 규칙 정의
- [x] 제약 조건 정의
- [x] 비즈니스 정책 정의
- [x] 에러 처리 규칙 정의
- [x] `business-rules.md` 생성

### Phase 4: 검증
- [x] 모든 User Stories가 비즈니스 로직에 반영되었는지 확인
- [x] 비즈니스 규칙이 일관성 있는지 확인
- [x] 도메인 모델이 완전한지 확인

---

모든 질문에 답변하신 후 "완료" 또는 "done"이라고 말씀해주세요.
