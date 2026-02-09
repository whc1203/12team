# Component Methods

## 개요

이 문서는 각 컴포넌트의 주요 메서드 시그니처와 목적을 정의합니다.

**참고**: 상세한 비즈니스 규칙 및 로직은 CONSTRUCTION 단계의 Functional Design에서 정의됩니다.

---

## 1. Frontend Components

### 1.1 Customer UI Component

#### Menu View Methods

**`loadMenus()`**
- **목적**: 메뉴 목록을 서버에서 로드하여 화면에 표시
- **입력**: 없음
- **출력**: `Promise<Menu[]>`
- **설명**: API를 호출하여 카테고리별 메뉴 목록을 가져옴

**`filterMenusByCategory(categoryId: string)`**
- **목적**: 특정 카테고리의 메뉴만 필터링하여 표시
- **입력**: `categoryId: string` - 카테고리 ID
- **출력**: `Menu[]`
- **설명**: 선택된 카테고리의 메뉴만 화면에 표시

**`showMenuDetail(menuId: string)`**
- **목적**: 메뉴 상세 정보를 모달로 표시
- **입력**: `menuId: string` - 메뉴 ID
- **출력**: `void`
- **설명**: 메뉴 상세 정보 (이름, 가격, 설명, 이미지)를 표시

#### Cart View Methods

**`addToCart(menuId: string, quantity: number)`**
- **목적**: 메뉴를 장바구니에 추가
- **입력**: `menuId: string`, `quantity: number`
- **출력**: `void`
- **설명**: 선택한 메뉴를 장바구니에 추가하고 Browser Cookies에 저장

**`removeFromCart(menuId: string)`**
- **목적**: 장바구니에서 메뉴 삭제
- **입력**: `menuId: string` - 메뉴 ID
- **출력**: `void`
- **설명**: 장바구니에서 특정 메뉴를 제거하고 Cookies 업데이트

**`updateQuantity(menuId: string, quantity: number)`**
- **목적**: 장바구니 메뉴 수량 변경
- **입력**: `menuId: string`, `quantity: number`
- **출력**: `void`
- **설명**: 장바구니 메뉴의 수량을 증가/감소시키고 Cookies 업데이트

**`calculateTotal()`**
- **목적**: 장바구니 총 금액 계산
- **입력**: 없음
- **출력**: `number`
- **설명**: 장바구니의 모든 메뉴 금액을 합산하여 총액 반환

**`clearCart()`**
- **목적**: 장바구니 비우기
- **입력**: 없음
- **출력**: `void`
- **설명**: 장바구니의 모든 메뉴를 삭제하고 Cookies 업데이트


#### Order View Methods

**`submitOrder()`**
- **목적**: 장바구니의 메뉴를 주문으로 전환
- **입력**: 없음
- **출력**: `Promise<OrderResponse>`
- **설명**: 장바구니 내용을 서버로 전송하여 주문 생성

**`loadOrderHistory()`**
- **목적**: 현재 세션의 주문 내역 로드
- **입력**: 없음
- **출력**: `Promise<Order[]>`
- **설명**: 현재 테이블 세션의 주문 내역을 서버에서 가져옴

**`showOrderDetail(orderId: string)`**
- **목적**: 주문 상세 정보 표시
- **입력**: `orderId: string` - 주문 ID
- **출력**: `void`
- **설명**: 특정 주문의 상세 정보를 모달로 표시

#### Auth Methods

**`autoLogin()`**
- **목적**: Browser Cookies를 사용한 자동 로그인
- **입력**: 없음
- **출력**: `Promise<AuthResponse>`
- **설명**: Cookies에 저장된 테이블 정보로 자동 로그인 시도

**`logout()`**
- **목적**: 로그아웃 처리
- **입력**: 없음
- **출력**: `void`
- **설명**: 세션 종료 및 Cookies 삭제

---

### 1.2 Admin UI Component

#### Order Dashboard Methods

**`loadOrderDashboard()`**
- **목적**: 전체 주문 대시보드 로드
- **입력**: 없음
- **출력**: `Promise<DashboardData>`
- **설명**: 테이블별 주문 현황을 그리드 형태로 표시

**`connectSSE()`**
- **목적**: SSE 연결 생성 및 실시간 업데이트 수신
- **입력**: 없음
- **출력**: `EventSource`
- **설명**: 서버와 SSE 연결을 맺고 실시간 주문 이벤트 수신

**`handleOrderEvent(event: OrderEvent)`**
- **목적**: SSE로 수신한 주문 이벤트 처리
- **입력**: `event: OrderEvent` - 주문 이벤트 데이터
- **출력**: `void`
- **설명**: 신규 주문 또는 상태 변경 이벤트를 화면에 반영

**`updateOrderStatus(orderId: string, status: string)`**
- **목적**: 주문 상태 변경
- **입력**: `orderId: string`, `status: string` (대기중/준비중/완료)
- **출력**: `Promise<void>`
- **설명**: 주문 상태를 변경하고 서버에 전송

**`deleteOrder(orderId: string)`**
- **목적**: 주문 삭제
- **입력**: `orderId: string` - 주문 ID
- **출력**: `Promise<void>`
- **설명**: 특정 주문을 삭제하고 총액 재계산

**`showOrderDetail(orderId: string)`**
- **목적**: 주문 전체 메뉴 목록 표시
- **입력**: `orderId: string` - 주문 ID
- **출력**: `void`
- **설명**: 주문 카드 클릭 시 전체 메뉴 목록을 모달로 표시


#### Table Management Methods

**`loadTables()`**
- **목적**: 테이블 목록 로드
- **입력**: 없음
- **출력**: `Promise<Table[]>`
- **설명**: 매장의 모든 테이블 정보를 서버에서 가져옴

**`setupTable(tableNumber: string, password: string)`**
- **목적**: 테이블 초기 설정
- **입력**: `tableNumber: string`, `password: string`
- **출력**: `Promise<void>`
- **설명**: 테이블 번호와 비밀번호를 설정하고 세션 생성

**`completeTableSession(tableId: string)`**
- **목적**: 테이블 세션 종료 (이용 완료)
- **입력**: `tableId: string` - 테이블 ID
- **출력**: `Promise<void>`
- **설명**: 테이블 세션을 종료하고 주문 내역을 과거 이력으로 이동

**`loadTableHistory(tableId: string, dateFilter?: string)`**
- **목적**: 테이블 과거 주문 내역 조회
- **입력**: `tableId: string`, `dateFilter?: string` (선택사항)
- **출력**: `Promise<OrderHistory[]>`
- **설명**: 특정 테이블의 과거 주문 내역을 날짜 필터링하여 조회

#### Menu Management Methods

**`loadMenus()`**
- **목적**: 메뉴 목록 로드
- **입력**: 없음
- **출력**: `Promise<Menu[]>`
- **설명**: 카테고리별 메뉴 목록을 서버에서 가져옴

**`createMenu(menuData: MenuInput)`**
- **목적**: 새 메뉴 등록
- **입력**: `menuData: MenuInput` (메뉴명, 가격, 설명, 카테고리, 이미지)
- **출력**: `Promise<Menu>`
- **설명**: 새로운 메뉴를 등록하고 이미지를 Cloud Storage에 업로드

**`updateMenu(menuId: string, menuData: MenuInput)`**
- **목적**: 메뉴 정보 수정
- **입력**: `menuId: string`, `menuData: MenuInput`
- **출력**: `Promise<Menu>`
- **설명**: 기존 메뉴 정보를 수정하고 필요 시 이미지 업데이트

**`deleteMenu(menuId: string)`**
- **목적**: 메뉴 삭제
- **입력**: `menuId: string` - 메뉴 ID
- **출력**: `Promise<void>`
- **설명**: 특정 메뉴를 삭제하고 관련 이미지도 제거

**`reorderMenus(menuIds: string[])`**
- **목적**: 메뉴 노출 순서 변경
- **입력**: `menuIds: string[]` - 새로운 순서의 메뉴 ID 배열
- **출력**: `Promise<void>`
- **설명**: 메뉴 노출 순서를 변경하고 서버에 저장

#### Auth Methods

**`login(storeId: string, username: string, password: string)`**
- **목적**: 관리자 로그인
- **입력**: `storeId: string`, `username: string`, `password: string`
- **출력**: `Promise<AuthResponse>`
- **설명**: 관리자 인증 후 JWT 토큰 발급

**`logout()`**
- **목적**: 로그아웃 처리
- **입력**: 없음
- **출력**: `void`
- **설명**: 세션 종료 및 토큰 삭제

---

## 2. API Layer Components

### 2.1 Customer API Component

#### Auth Endpoints

**`POST /api/customer/auth/login`**
- **목적**: 테이블 로그인
- **입력**: `{ storeId: string, tableNumber: string, password: string }`
- **출력**: `{ token: string, expiresIn: number }`
- **설명**: 테이블 인증 후 JWT 토큰 발급

**`POST /api/customer/auth/refresh`**
- **목적**: 토큰 갱신
- **입력**: `{ refreshToken: string }`
- **출력**: `{ token: string, expiresIn: number }`
- **설명**: 만료된 토큰을 갱신

#### Menu Endpoints

**`GET /api/customer/menus`**
- **목적**: 메뉴 목록 조회
- **입력**: Query params: `categoryId?: string`
- **출력**: `Menu[]`
- **설명**: 카테고리별 메뉴 목록 반환

**`GET /api/customer/menus/:id`**
- **목적**: 메뉴 상세 조회
- **입력**: Path param: `id: string`
- **출력**: `Menu`
- **설명**: 특정 메뉴의 상세 정보 반환

#### Order Endpoints

**`POST /api/customer/orders`**
- **목적**: 주문 생성
- **입력**: `{ sessionId: string, items: OrderItem[] }`
- **출력**: `{ orderId: string, orderNumber: string, totalAmount: number }`
- **설명**: 장바구니 내용을 주문으로 생성

**`GET /api/customer/orders`**
- **목적**: 주문 내역 조회
- **입력**: Query params: `sessionId: string`
- **출력**: `Order[]`
- **설명**: 현재 세션의 주문 내역 반환

**`GET /api/customer/orders/:id`**
- **목적**: 주문 상세 조회
- **입력**: Path param: `id: string`
- **출력**: `Order`
- **설명**: 특정 주문의 상세 정보 반환


### 2.2 Admin API Component

#### Auth Endpoints

**`POST /api/admin/auth/login`**
- **목적**: 관리자 로그인
- **입력**: `{ storeId: string, username: string, password: string }`
- **출력**: `{ token: string, expiresIn: number }`
- **설명**: 관리자 인증 후 JWT 토큰 발급

**`POST /api/admin/auth/refresh`**
- **목적**: 토큰 갱신
- **입력**: `{ refreshToken: string }`
- **출력**: `{ token: string, expiresIn: number }`
- **설명**: 만료된 토큰을 갱신

#### Order Endpoints

**`GET /api/admin/orders`**
- **목적**: 전체 주문 목록 조회
- **입력**: Query params: `storeId: string, status?: string`
- **출력**: `Order[]`
- **설명**: 매장의 모든 활성 주문 반환

**`GET /api/admin/orders/stream`**
- **목적**: SSE 실시간 주문 스트림
- **입력**: Query params: `storeId: string`
- **출력**: `EventStream`
- **설명**: 실시간 주문 이벤트를 SSE로 전송

**`PATCH /api/admin/orders/:id/status`**
- **목적**: 주문 상태 변경
- **입력**: Path param: `id: string`, Body: `{ status: string }`
- **출력**: `Order`
- **설명**: 주문 상태를 대기중/준비중/완료로 변경

**`DELETE /api/admin/orders/:id`**
- **목적**: 주문 삭제
- **입력**: Path param: `id: string`
- **출력**: `{ success: boolean }`
- **설명**: 특정 주문을 삭제

#### Table Endpoints

**`GET /api/admin/tables`**
- **목적**: 테이블 목록 조회
- **입력**: Query params: `storeId: string`
- **출력**: `Table[]`
- **설명**: 매장의 모든 테이블 정보 반환

**`POST /api/admin/tables`**
- **목적**: 테이블 생성
- **입력**: `{ storeId: string, tableNumber: string, password: string }`
- **출력**: `Table`
- **설명**: 새로운 테이블 생성 및 초기 설정

**`PATCH /api/admin/tables/:id`**
- **목적**: 테이블 설정 수정
- **입력**: Path param: `id: string`, Body: `{ tableNumber?: string, password?: string }`
- **출력**: `Table`
- **설명**: 테이블 정보 수정

**`POST /api/admin/tables/:id/complete-session`**
- **목적**: 테이블 세션 종료
- **입력**: Path param: `id: string`
- **출력**: `{ success: boolean }`
- **설명**: 테이블 이용 완료 처리 및 주문 내역 아카이빙

**`GET /api/admin/tables/:id/history`**
- **목적**: 테이블 과거 주문 내역 조회
- **입력**: Path param: `id: string`, Query params: `dateFrom?: string, dateTo?: string`
- **출력**: `OrderHistory[]`
- **설명**: 특정 테이블의 과거 주문 내역 반환

#### Menu Endpoints

**`GET /api/admin/menus`**
- **목적**: 메뉴 목록 조회
- **입력**: Query params: `storeId: string, categoryId?: string`
- **출력**: `Menu[]`
- **설명**: 카테고리별 메뉴 목록 반환

**`POST /api/admin/menus`**
- **목적**: 메뉴 등록
- **입력**: `{ storeId: string, categoryId: string, name: string, price: number, description: string, image: File }`
- **출력**: `Menu`
- **설명**: 새로운 메뉴 등록 및 이미지 업로드

**`PATCH /api/admin/menus/:id`**
- **목적**: 메뉴 수정
- **입력**: Path param: `id: string`, Body: `{ name?: string, price?: number, description?: string, image?: File }`
- **출력**: `Menu`
- **설명**: 메뉴 정보 수정

**`DELETE /api/admin/menus/:id`**
- **목적**: 메뉴 삭제
- **입력**: Path param: `id: string`
- **출력**: `{ success: boolean }`
- **설명**: 특정 메뉴 삭제

**`PATCH /api/admin/menus/reorder`**
- **목적**: 메뉴 순서 변경
- **입력**: `{ menuIds: string[] }`
- **출력**: `{ success: boolean }`
- **설명**: 메뉴 노출 순서 변경

---

## 3. Business Logic Layer Components

### 3.1 Auth Service Component

**`generate_jwt_token(user_id: str, user_type: str, store_id: str) -> str`**
- **목적**: JWT 토큰 생성
- **입력**: `user_id: str`, `user_type: str` (customer/admin), `store_id: str`
- **출력**: `str` - JWT 토큰
- **설명**: 사용자 정보를 포함한 JWT 토큰 생성 (16시간 만료)

**`verify_jwt_token(token: str) -> dict`**
- **목적**: JWT 토큰 검증
- **입력**: `token: str` - JWT 토큰
- **출력**: `dict` - 토큰 페이로드 (user_id, user_type, store_id)
- **설명**: 토큰 유효성 검증 및 페이로드 반환

**`hash_password(password: str) -> str`**
- **목적**: 비밀번호 해싱
- **입력**: `password: str` - 평문 비밀번호
- **출력**: `str` - 해싱된 비밀번호
- **설명**: bcrypt를 사용하여 비밀번호 해싱 (최소 10 rounds)

**`verify_password(password: str, hashed: str) -> bool`**
- **목적**: 비밀번호 검증
- **입력**: `password: str` - 평문 비밀번호, `hashed: str` - 해싱된 비밀번호
- **출력**: `bool` - 일치 여부
- **설명**: 입력된 비밀번호와 해싱된 비밀번호 비교

**`authenticate_table(store_id: str, table_number: str, password: str) -> dict`**
- **목적**: 테이블 인증
- **입력**: `store_id: str`, `table_number: str`, `password: str`
- **출력**: `dict` - 인증 결과 (token, session_id)
- **설명**: 테이블 정보 검증 후 JWT 토큰 및 세션 ID 반환

**`authenticate_admin(store_id: str, username: str, password: str) -> dict`**
- **목적**: 관리자 인증
- **입력**: `store_id: str`, `username: str`, `password: str`
- **출력**: `dict` - 인증 결과 (token, admin_id)
- **설명**: 관리자 정보 검증 후 JWT 토큰 반환

**`refresh_token(refresh_token: str) -> str`**
- **목적**: 토큰 갱신
- **입력**: `refresh_token: str` - 리프레시 토큰
- **출력**: `str` - 새로운 JWT 토큰
- **설명**: 리프레시 토큰을 검증하고 새로운 액세스 토큰 발급


### 3.2 Order Service Component

**`create_order(session_id: str, table_id: str, store_id: str, items: list) -> dict`**
- **목적**: 주문 생성
- **입력**: `session_id: str`, `table_id: str`, `store_id: str`, `items: list` (메뉴 ID, 수량)
- **출력**: `dict` - 주문 정보 (order_id, order_number, total_amount)
- **설명**: 주문 데이터 검증 후 데이터베이스에 저장

**`get_orders_by_session(session_id: str) -> list`**
- **목적**: 세션별 주문 조회
- **입력**: `session_id: str` - 세션 ID
- **출력**: `list` - 주문 목록
- **설명**: 특정 세션의 모든 주문 반환 (현재 활성 주문만)

**`get_orders_by_table(table_id: str) -> list`**
- **목적**: 테이블별 주문 조회
- **입력**: `table_id: str` - 테이블 ID
- **출력**: `list` - 주문 목록
- **설명**: 특정 테이블의 현재 세션 주문 반환

**`get_orders_by_store(store_id: str, status: str = None) -> list`**
- **목적**: 매장별 주문 조회
- **입력**: `store_id: str`, `status: str` (선택사항)
- **출력**: `list` - 주문 목록
- **설명**: 매장의 모든 활성 주문 반환 (상태 필터링 가능)

**`update_order_status(order_id: str, status: str) -> dict`**
- **목적**: 주문 상태 변경
- **입력**: `order_id: str`, `status: str` (대기중/준비중/완료)
- **출력**: `dict` - 업데이트된 주문 정보
- **설명**: 주문 상태를 변경하고 SSE 이벤트 발생

**`delete_order(order_id: str) -> bool`**
- **목적**: 주문 삭제
- **입력**: `order_id: str` - 주문 ID
- **출력**: `bool` - 삭제 성공 여부
- **설명**: 주문을 삭제하고 테이블 총액 재계산

**`calculate_order_total(items: list) -> float`**
- **목적**: 주문 총액 계산
- **입력**: `items: list` - 주문 아이템 목록 (메뉴 ID, 수량)
- **출력**: `float` - 총 금액
- **설명**: 각 아이템의 가격과 수량을 곱하여 총액 계산

**`validate_order(order_data: dict) -> bool`**
- **목적**: 주문 데이터 검증
- **입력**: `order_data: dict` - 주문 데이터
- **출력**: `bool` - 유효성 여부
- **설명**: 주문 데이터의 필수 필드 및 형식 검증

---

### 3.3 Menu Service Component

**`get_menus(store_id: str, category_id: str = None) -> list`**
- **목적**: 메뉴 목록 조회
- **입력**: `store_id: str`, `category_id: str` (선택사항)
- **출력**: `list` - 메뉴 목록
- **설명**: 카테고리별 메뉴 목록 반환 (노출 순서대로 정렬)

**`get_menu_by_id(menu_id: str) -> dict`**
- **목적**: 메뉴 상세 조회
- **입력**: `menu_id: str` - 메뉴 ID
- **출력**: `dict` - 메뉴 정보
- **설명**: 특정 메뉴의 상세 정보 반환

**`create_menu(store_id: str, category_id: str, name: str, price: float, description: str, image_file) -> dict`**
- **목적**: 메뉴 등록
- **입력**: `store_id: str`, `category_id: str`, `name: str`, `price: float`, `description: str`, `image_file`
- **출력**: `dict` - 생성된 메뉴 정보
- **설명**: 새로운 메뉴를 등록하고 이미지를 Cloud Storage에 업로드

**`update_menu(menu_id: str, name: str = None, price: float = None, description: str = None, image_file = None) -> dict`**
- **목적**: 메뉴 수정
- **입력**: `menu_id: str`, 수정할 필드들 (선택사항)
- **출력**: `dict` - 업데이트된 메뉴 정보
- **설명**: 메뉴 정보를 수정하고 필요 시 이미지 업데이트

**`delete_menu(menu_id: str) -> bool`**
- **목적**: 메뉴 삭제
- **입력**: `menu_id: str` - 메뉴 ID
- **출력**: `bool` - 삭제 성공 여부
- **설명**: 메뉴를 삭제하고 관련 이미지도 Cloud Storage에서 제거

**`reorder_menus(menu_ids: list) -> bool`**
- **목적**: 메뉴 순서 변경
- **입력**: `menu_ids: list` - 새로운 순서의 메뉴 ID 배열
- **출력**: `bool` - 성공 여부
- **설명**: 메뉴 노출 순서를 변경하고 데이터베이스에 저장

**`validate_menu(menu_data: dict) -> bool`**
- **목적**: 메뉴 데이터 검증
- **입력**: `menu_data: dict` - 메뉴 데이터
- **출력**: `bool` - 유효성 여부
- **설명**: 메뉴 데이터의 필수 필드 및 형식 검증 (가격 범위 등)

---

### 3.4 Table Service Component

**`create_table(store_id: str, table_number: str, password: str) -> dict`**
- **목적**: 테이블 생성
- **입력**: `store_id: str`, `table_number: str`, `password: str`
- **출력**: `dict` - 생성된 테이블 정보
- **설명**: 새로운 테이블을 생성하고 비밀번호 해싱

**`update_table(table_id: str, table_number: str = None, password: str = None) -> dict`**
- **목적**: 테이블 설정 수정
- **입력**: `table_id: str`, 수정할 필드들 (선택사항)
- **출력**: `dict` - 업데이트된 테이블 정보
- **설명**: 테이블 정보를 수정하고 필요 시 비밀번호 재해싱

**`start_session(table_id: str) -> str`**
- **목적**: 테이블 세션 시작
- **입력**: `table_id: str` - 테이블 ID
- **출력**: `str` - 세션 ID
- **설명**: 새로운 테이블 세션을 생성하고 세션 ID 반환

**`complete_session(table_id: str) -> bool`**
- **목적**: 테이블 세션 종료 (이용 완료)
- **입력**: `table_id: str` - 테이블 ID
- **출력**: `bool` - 성공 여부
- **설명**: 현재 세션을 종료하고 주문 내역을 OrderHistory로 이동

**`get_table_orders(table_id: str) -> list`**
- **목적**: 테이블 현재 주문 조회
- **입력**: `table_id: str` - 테이블 ID
- **출력**: `list` - 주문 목록
- **설명**: 테이블의 현재 활성 세션 주문 반환

**`get_table_history(table_id: str, date_from: str = None, date_to: str = None) -> list`**
- **목적**: 테이블 과거 내역 조회
- **입력**: `table_id: str`, `date_from: str`, `date_to: str` (선택사항)
- **출력**: `list` - 과거 주문 내역
- **설명**: 테이블의 과거 주문 내역을 날짜 필터링하여 반환

**`calculate_table_total(table_id: str) -> float`**
- **목적**: 테이블 총 주문액 계산
- **입력**: `table_id: str` - 테이블 ID
- **출력**: `float` - 총 금액
- **설명**: 테이블의 현재 세션 모든 주문 금액 합산


### 3.5 SSE Service Component

**`create_sse_connection(client_id: str, store_id: str) -> EventSource`**
- **목적**: SSE 연결 생성
- **입력**: `client_id: str`, `store_id: str`
- **출력**: `EventSource` - SSE 연결 객체
- **설명**: 클라이언트와 SSE 연결을 맺고 연결 정보 저장

**`broadcast_order_event(store_id: str, event_type: str, order_data: dict) -> None`**
- **목적**: 주문 이벤트 브로드캐스트
- **입력**: `store_id: str`, `event_type: str` (new_order/status_change), `order_data: dict`
- **출력**: `None`
- **설명**: 특정 매장의 모든 연결된 클라이언트에 이벤트 전송

**`send_event_to_client(client_id: str, event_data: dict) -> None`**
- **목적**: 특정 클라이언트에 이벤트 전송
- **입력**: `client_id: str`, `event_data: dict`
- **출력**: `None`
- **설명**: 특정 클라이언트에만 이벤트 전송

**`close_connection(client_id: str) -> None`**
- **목적**: 연결 종료
- **입력**: `client_id: str` - 클라이언트 ID
- **출력**: `None`
- **설명**: SSE 연결을 종료하고 연결 정보 삭제

**`manage_event_queue(store_id: str) -> None`**
- **목적**: 이벤트 큐 관리
- **입력**: `store_id: str` - 매장 ID
- **출력**: `None`
- **설명**: 이벤트 큐를 관리하고 순차적으로 전송

**`get_active_connections(store_id: str) -> list`**
- **목적**: 활성 연결 조회
- **입력**: `store_id: str` - 매장 ID
- **출력**: `list` - 활성 연결 목록
- **설명**: 특정 매장의 모든 활성 SSE 연결 반환

---

### 3.6 Storage Service Component

**`upload_image(file, file_name: str, folder: str = "menus") -> str`**
- **목적**: 이미지 업로드
- **입력**: `file` - 이미지 파일, `file_name: str`, `folder: str` (기본값: "menus")
- **출력**: `str` - 업로드된 이미지 URL
- **설명**: 이미지를 Cloud Storage에 업로드하고 URL 반환

**`get_image_url(file_path: str) -> str`**
- **목적**: 이미지 URL 조회
- **입력**: `file_path: str` - 파일 경로
- **출력**: `str` - 이미지 URL
- **설명**: Cloud Storage에 저장된 이미지의 공개 URL 반환

**`delete_image(file_path: str) -> bool`**
- **목적**: 이미지 삭제
- **입력**: `file_path: str` - 파일 경로
- **출력**: `bool` - 삭제 성공 여부
- **설명**: Cloud Storage에서 이미지 파일 삭제

**`validate_image(file) -> bool`**
- **목적**: 이미지 파일 검증
- **입력**: `file` - 이미지 파일
- **출력**: `bool` - 유효성 여부
- **설명**: 이미지 파일 형식, 크기 등을 검증

**`generate_unique_filename(original_filename: str) -> str`**
- **목적**: 고유 파일명 생성
- **입력**: `original_filename: str` - 원본 파일명
- **출력**: `str` - 고유 파일명
- **설명**: 타임스탬프와 UUID를 사용하여 고유한 파일명 생성

---

## 4. Data Access Layer Components

### 4.1 Database Access Component

**참고**: 각 Service Component가 직접 데이터베이스에 접근하므로, 별도의 메서드 정의 없이 ORM 또는 Raw SQL을 사용합니다.

**주요 접근 패턴**:
- **ORM 사용 시**: SQLAlchemy, Django ORM 등의 모델 메서드 사용
- **Raw SQL 사용 시**: Prepared Statements를 통한 안전한 쿼리 실행
- **트랜잭션 관리**: 데이터 일관성을 위한 트랜잭션 처리
- **Connection Pooling**: 성능 최적화를 위한 연결 풀 사용

**데이터베이스 테이블**:
- Store, Admin, Table, TableSession
- MenuCategory, MenuItem
- Order, OrderItem, OrderHistory

---

## 메서드 명명 규칙

### Python (Backend)
- **함수명**: snake_case (예: `create_order`, `get_menu_by_id`)
- **클래스명**: PascalCase (예: `OrderService`, `AuthService`)
- **상수**: UPPER_SNAKE_CASE (예: `MAX_SESSION_TIME`)

### JavaScript/TypeScript (Frontend)
- **함수명**: camelCase (예: `loadMenus`, `addToCart`)
- **클래스명**: PascalCase (예: `CustomerUI`, `AdminDashboard`)
- **상수**: UPPER_SNAKE_CASE (예: `API_BASE_URL`)

---

## 에러 처리

모든 메서드는 다음과 같은 에러 처리 패턴을 따릅니다:

**Backend (Python)**:
```python
try:
    # 비즈니스 로직
    result = perform_operation()
    return result
except ValidationError as e:
    # 검증 에러 처리
    raise HTTPException(status_code=400, detail=str(e))
except DatabaseError as e:
    # 데이터베이스 에러 처리
    log_error(e)
    raise HTTPException(status_code=500, detail="Database error")
except Exception as e:
    # 기타 에러 처리
    log_error(e)
    raise HTTPException(status_code=500, detail="Internal server error")
```

**Frontend (JavaScript/TypeScript)**:
```javascript
try {
    // API 호출
    const response = await apiCall();
    return response.data;
} catch (error) {
    // 에러 처리
    if (error.response) {
        // 서버 응답 에러
        showErrorMessage(error.response.data.message);
    } else if (error.request) {
        // 네트워크 에러
        showErrorMessage("Network error. Please try again.");
    } else {
        // 기타 에러
        showErrorMessage("An error occurred. Please try again.");
    }
    throw error;
}
```

---

## 비동기 처리

### Backend
- **비동기 메서드**: `async def` 키워드 사용
- **데이터베이스 쿼리**: 비동기 ORM 또는 비동기 드라이버 사용
- **SSE**: 비동기 이벤트 스트림 처리

### Frontend
- **API 호출**: `async/await` 또는 Promise 사용
- **SSE**: EventSource API 사용
- **상태 관리**: React/Vue/Angular의 상태 관리 라이브러리 활용

---

## 보안 고려사항

### 인증/인가
- 모든 API 엔드포인트는 JWT 토큰 검증 필요 (public 엔드포인트 제외)
- 관리자 전용 엔드포인트는 추가 권한 검증

### 입력 검증
- 모든 사용자 입력은 서버 측에서 검증
- SQL Injection 방지를 위한 Prepared Statements 사용
- XSS 방지를 위한 입력 이스케이핑

### 비밀번호 보안
- bcrypt 해싱 (최소 10 rounds)
- 평문 비밀번호는 절대 저장하지 않음

---

## 성능 최적화

### 캐싱
- 메뉴 데이터 캐싱 (Redis 등)
- 자주 조회되는 데이터 캐싱

### 데이터베이스
- 적절한 인덱싱
- Connection Pooling
- 쿼리 최적화

### API
- 응답 시간 < 500ms 목표
- 페이지네이션 또는 무한 스크롤
- 압축 (gzip)

---

## 테스트 전략

### Unit Test
- 각 메서드의 단위 테스트
- Mock 객체를 사용한 의존성 격리

### Integration Test
- API 엔드포인트 테스트
- 데이터베이스 통합 테스트

### E2E Test
- 사용자 시나리오 기반 테스트
- Frontend와 Backend 통합 테스트

---

**참고**: 이 문서는 고수준 메서드 시그니처를 정의합니다. 상세한 비즈니스 규칙, 알고리즘, 데이터 검증 로직은 CONSTRUCTION 단계의 Functional Design에서 정의됩니다.
