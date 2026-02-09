# Business Rules - Table Order Service

## 개요

Table Order Service의 비즈니스 규칙, 검증 로직, 제약 조건, 에러 처리 규칙을 정의합니다.

**설계 원칙**:
- 명확한 검증 규칙
- 일관된 에러 처리
- 사용자 친화적인 에러 메시지
- 데이터 무결성 보장

---

## 1. 인증 및 권한 규칙

### 1.1 테이블 인증 규칙

**규칙 ID**: AUTH-TABLE-001

**규칙**: 테이블 로그인 시 매장 식별자, 테이블 번호, 비밀번호가 모두 일치해야 함

**검증 로직**:
```python
def validate_table_login(store_identifier, table_number, password):
    # 1. 매장 존재 확인
    store = Store.objects.filter(store_identifier=store_identifier).first()
    if not store:
        raise ValidationError("매장을 찾을 수 없습니다.")
    
    # 2. 테이블 존재 확인
    table = Table.objects.filter(
        store_id=store.id,
        table_number=table_number
    ).first()
    if not table:
        raise ValidationError("테이블을 찾을 수 없습니다.")
    
    # 3. 비밀번호 검증
    if not verify_password(password, table.password_hash):
        raise ValidationError("비밀번호가 일치하지 않습니다.")
    
    # 4. 활성 세션 확인
    active_session = TableSession.objects.filter(
        table_id=table.id,
        is_active=True
    ).first()
    if not active_session:
        raise ValidationError("활성 세션이 없습니다. 관리자에게 문의하세요.")
    
    return table, active_session
```

**에러 메시지**:
- 매장 없음: "매장을 찾을 수 없습니다."
- 테이블 없음: "테이블을 찾을 수 없습니다."
- 비밀번호 불일치: "비밀번호가 일치하지 않습니다."
- 활성 세션 없음: "활성 세션이 없습니다. 관리자에게 문의하세요."

---

### 1.2 관리자 인증 규칙

**규칙 ID**: AUTH-ADMIN-001

**규칙**: 관리자 로그인 시 매장 식별자, 사용자명, 비밀번호가 모두 일치해야 함

**검증 로직**:
```python
def validate_admin_login(store_identifier, username, password):
    # 1. 매장 존재 확인
    store = Store.objects.filter(store_identifier=store_identifier).first()
    if not store:
        raise ValidationError("매장을 찾을 수 없습니다.")
    
    # 2. 관리자 존재 확인
    admin = Admin.objects.filter(
        store_id=store.id,
        username=username
    ).first()
    if not admin:
        raise ValidationError("사용자명 또는 비밀번호가 일치하지 않습니다.")
    
    # 3. 비밀번호 검증
    if not verify_password(password, admin.password_hash):
        raise ValidationError("사용자명 또는 비밀번호가 일치하지 않습니다.")
    
    return admin
```

**에러 메시지**:
- 매장 없음: "매장을 찾을 수 없습니다."
- 인증 실패: "사용자명 또는 비밀번호가 일치하지 않습니다." (보안상 구체적인 이유 숨김)

---

### 1.3 JWT 토큰 규칙

**규칙 ID**: AUTH-JWT-001

**규칙**: JWT 토큰은 16시간 동안 유효하며, 만료 시 자동 로그아웃

**토큰 생성**:
```python
def generate_jwt_token(user_id, user_type, store_id):
    payload = {
        'user_id': user_id,
        'user_type': user_type,  # 'customer' or 'admin'
        'store_id': store_id,
        'exp': datetime.utcnow() + timedelta(hours=16),
        'iat': datetime.utcnow()
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
    return token
```

**토큰 검증**:
```python
def verify_jwt_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        raise ValidationError("세션이 만료되었습니다. 다시 로그인해주세요.")
    except jwt.InvalidTokenError:
        raise ValidationError("유효하지 않은 토큰입니다.")
```

**에러 메시지**:
- 토큰 만료: "세션이 만료되었습니다. 다시 로그인해주세요."
- 토큰 무효: "유효하지 않은 토큰입니다."

---

### 1.4 비밀번호 해싱 규칙

**규칙 ID**: AUTH-PASSWORD-001

**규칙**: 모든 비밀번호는 bcrypt로 해싱 (최소 10 rounds)

**해싱**:
```python
import bcrypt

def hash_password(password):
    # bcrypt 10 rounds 이상
    salt = bcrypt.gensalt(rounds=10)
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')
```

**검증**:
```python
def verify_password(password, hashed):
    return bcrypt.checkpw(
        password.encode('utf-8'),
        hashed.encode('utf-8')
    )
```

---

## 2. 주문 생성 규칙

### 2.1 주문 번호 생성 규칙

**규칙 ID**: ORDER-NUMBER-001

**규칙**: 주문 번호는 날짜 기반 형식 (YYYYMMDD-NNN)

**생성 로직**:
```python
def generate_order_number(store_id):
    today = datetime.now().strftime('%Y%m%d')
    
    # 오늘 날짜의 마지막 주문 번호 조회
    last_order = Order.objects.filter(
        store_id=store_id,
        order_number__startswith=today
    ).order_by('-order_number').first()
    
    if last_order:
        # 마지막 순번 추출 (예: 20260209-001 → 001)
        last_seq = int(last_order.order_number.split('-')[1])
        new_seq = last_seq + 1
    else:
        new_seq = 1
    
    # 3자리 순번 (001, 002, ...)
    order_number = f"{today}-{new_seq:03d}"
    return order_number
```

**예시**:
- `20260209-001`
- `20260209-002`
- `20260209-100`

---

### 2.2 주문 아이템 검증 규칙

**규칙 ID**: ORDER-ITEM-001

**규칙**: 주문 아이템은 최소 1개 이상이어야 하며, 각 아이템의 수량은 양수여야 함

**검증 로직**:
```python
def validate_order_items(items):
    # 1. 아이템 개수 확인
    if not items or len(items) == 0:
        raise ValidationError("주문할 메뉴를 선택해주세요.")
    
    # 2. 각 아이템 검증
    for item in items:
        # 메뉴 ID 확인
        if not item.get('menu_id'):
            raise ValidationError("메뉴 ID가 누락되었습니다.")
        
        # 수량 확인
        quantity = item.get('quantity', 0)
        if quantity <= 0:
            raise ValidationError("수량은 1개 이상이어야 합니다.")
        
        # 메뉴 존재 확인
        menu = MenuItem.objects.filter(id=item['menu_id']).first()
        if not menu:
            raise ValidationError(f"메뉴를 찾을 수 없습니다. (ID: {item['menu_id']})")
        
        # 품절 확인
        if not menu.is_available:
            raise ValidationError(f"'{menu.name}' 메뉴는 현재 품절입니다.")
    
    return True
```

**에러 메시지**:
- 아이템 없음: "주문할 메뉴를 선택해주세요."
- 메뉴 ID 누락: "메뉴 ID가 누락되었습니다."
- 수량 0 이하: "수량은 1개 이상이어야 합니다."
- 메뉴 없음: "메뉴를 찾을 수 없습니다. (ID: {menu_id})"
- 품절: "'{menu_name}' 메뉴는 현재 품절입니다."

---

### 2.3 주문 총액 계산 규칙

**규칙 ID**: ORDER-TOTAL-001

**규칙**: 주문 총액은 각 아이템의 (가격 × 수량) 합계

**계산 로직**:
```python
def calculate_order_total(items):
    total = 0
    for item in items:
        menu = MenuItem.objects.get(id=item['menu_id'])
        subtotal = menu.price * item['quantity']
        total += subtotal
    
    return total
```

**검증**:
```python
def validate_order_total(calculated_total, provided_total):
    if abs(calculated_total - provided_total) > 0.01:  # 소수점 오차 허용
        raise ValidationError("주문 금액이 일치하지 않습니다.")
```

---

### 2.4 주문 스냅샷 규칙

**규칙 ID**: ORDER-SNAPSHOT-001

**규칙**: 주문 시점의 메뉴명과 가격을 스냅샷으로 저장

**스냅샷 생성**:
```python
def create_order_item_snapshot(menu_id, quantity):
    menu = MenuItem.objects.get(id=menu_id)
    
    return {
        'menu_id': menu.id,
        'menu_name_snapshot': menu.name,
        'price_snapshot': menu.price,
        'quantity': quantity,
        'subtotal': menu.price * quantity
    }
```

**이유**:
- 메뉴 가격 변경 시 기존 주문 가격 유지
- 메뉴 삭제 시 주문 내역 보존

---

## 3. 주문 상태 관리 규칙

### 3.1 주문 상태 전이 규칙

**규칙 ID**: ORDER-STATUS-001

**규칙**: 주문 상태는 선형 전이만 허용 (대기중 → 준비중 → 완료)

**허용되는 전이**:
- 대기중 → 준비중 ✅
- 준비중 → 완료 ✅

**허용되지 않는 전이**:
- 대기중 → 완료 ❌
- 준비중 → 대기중 ❌
- 완료 → 준비중 ❌
- 완료 → 대기중 ❌

**검증 로직**:
```python
def validate_status_transition(current_status, new_status):
    allowed_transitions = {
        '대기중': ['준비중'],
        '준비중': ['완료'],
        '완료': []
    }
    
    if new_status not in allowed_transitions.get(current_status, []):
        raise ValidationError(
            f"'{current_status}'에서 '{new_status}'로 상태 변경이 불가능합니다."
        )
    
    return True
```

**에러 메시지**:
- 잘못된 전이: "'{current_status}'에서 '{new_status}'로 상태 변경이 불가능합니다."

---

### 3.2 주문 상태 변경 권한 규칙

**규칙 ID**: ORDER-STATUS-002

**규칙**: 관리자만 주문 상태를 변경할 수 있음

**검증 로직**:
```python
def validate_status_change_permission(user_type):
    if user_type != 'admin':
        raise PermissionError("주문 상태 변경 권한이 없습니다.")
    
    return True
```

**에러 메시지**:
- 권한 없음: "주문 상태 변경 권한이 없습니다."

---

## 4. 메뉴 관리 규칙

### 4.1 메뉴 가격 검증 규칙

**규칙 ID**: MENU-PRICE-001

**규칙**: 메뉴 가격은 양수만 허용 (> 0)

**검증 로직**:
```python
def validate_menu_price(price):
    if price <= 0:
        raise ValidationError("메뉴 가격은 0보다 커야 합니다.")
    
    if price > 10000000:  # 최대 가격 제한 (1천만원)
        raise ValidationError("메뉴 가격이 너무 높습니다.")
    
    return True
```

**에러 메시지**:
- 가격 0 이하: "메뉴 가격은 0보다 커야 합니다."
- 가격 너무 높음: "메뉴 가격이 너무 높습니다."

---

### 4.2 메뉴 필수 필드 검증 규칙

**규칙 ID**: MENU-REQUIRED-001

**규칙**: 메뉴명, 가격, 카테고리는 필수 입력

**검증 로직**:
```python
def validate_menu_required_fields(menu_data):
    required_fields = ['name', 'price', 'category_id']
    
    for field in required_fields:
        if not menu_data.get(field):
            raise ValidationError(f"{field}는 필수 입력 항목입니다.")
    
    # 메뉴명 길이 확인
    if len(menu_data['name']) > 100:
        raise ValidationError("메뉴명은 100자 이내로 입력해주세요.")
    
    # 설명 길이 확인
    if menu_data.get('description') and len(menu_data['description']) > 500:
        raise ValidationError("메뉴 설명은 500자 이내로 입력해주세요.")
    
    return True
```

**에러 메시지**:
- 필수 필드 누락: "{field}는 필수 입력 항목입니다."
- 메뉴명 길이 초과: "메뉴명은 100자 이내로 입력해주세요."
- 설명 길이 초과: "메뉴 설명은 500자 이내로 입력해주세요."

---

### 4.3 메뉴 이미지 검증 규칙

**규칙 ID**: MENU-IMAGE-001

**규칙**: 이미지 파일은 JPG, PNG, WEBP 형식만 허용, 최대 5MB

**검증 로직**:
```python
def validate_menu_image(image_file):
    # 파일 형식 확인
    allowed_extensions = ['.jpg', '.jpeg', '.png', '.webp']
    file_ext = os.path.splitext(image_file.name)[1].lower()
    
    if file_ext not in allowed_extensions:
        raise ValidationError(
            "이미지 파일은 JPG, PNG, WEBP 형식만 허용됩니다."
        )
    
    # 파일 크기 확인 (5MB)
    max_size = 5 * 1024 * 1024  # 5MB
    if image_file.size > max_size:
        raise ValidationError("이미지 파일 크기는 5MB 이하여야 합니다.")
    
    return True
```

**에러 메시지**:
- 잘못된 형식: "이미지 파일은 JPG, PNG, WEBP 형식만 허용됩니다."
- 파일 크기 초과: "이미지 파일 크기는 5MB 이하여야 합니다."

---

### 4.4 메뉴 삭제 규칙

**규칙 ID**: MENU-DELETE-001

**규칙**: 메뉴 삭제 시 기존 주문은 유지되며, 스냅샷으로 메뉴명 보존

**삭제 로직**:
```python
def delete_menu(menu_id):
    menu = MenuItem.objects.get(id=menu_id)
    
    # 기존 주문 확인 (정보 제공용)
    order_count = OrderItem.objects.filter(menu_id=menu_id).count()
    if order_count > 0:
        # 경고 메시지 (삭제는 허용)
        logger.info(f"Menu {menu_id} has {order_count} order items")
    
    # 이미지 삭제
    if menu.image_url:
        delete_image_from_storage(menu.image_url)
    
    # 메뉴 삭제
    menu.delete()
    
    return True
```

**참고**: OrderItem의 `menu_name_snapshot`으로 메뉴명 보존

---

## 5. 테이블 세션 관리 규칙

### 5.1 활성 세션 제약 규칙

**규칙 ID**: SESSION-ACTIVE-001

**규칙**: 한 테이블은 동시에 하나의 활성 세션만 가질 수 있음

**검증 로직**:
```python
def validate_single_active_session(table_id):
    active_sessions = TableSession.objects.filter(
        table_id=table_id,
        is_active=True
    ).count()
    
    if active_sessions > 1:
        raise ValidationError(
            "테이블에 여러 개의 활성 세션이 존재합니다. 관리자에게 문의하세요."
        )
    
    return True
```

**에러 메시지**:
- 다중 활성 세션: "테이블에 여러 개의 활성 세션이 존재합니다. 관리자에게 문의하세요."

---

### 5.2 세션 종료 규칙

**규칙 ID**: SESSION-END-001

**규칙**: 세션 종료 시 해당 세션의 모든 주문이 OrderHistory로 이동

**종료 로직**:
```python
def complete_table_session(table_id):
    # 활성 세션 조회
    session = TableSession.objects.filter(
        table_id=table_id,
        is_active=True
    ).first()
    
    if not session:
        raise ValidationError("활성 세션이 없습니다.")
    
    # 트랜잭션 시작
    with transaction.atomic():
        # 세션의 모든 주문 조회
        orders = Order.objects.filter(session_id=session.id)
        
        # OrderHistory로 복사
        for order in orders:
            OrderHistory.objects.create(
                store_id=order.store_id,
                table_id=order.table_id,
                session_id=order.session_id,
                order_id=order.id,
                order_number=order.order_number,
                total_amount=order.total_amount,
                order_created_at=order.created_at,
                session_completed_at=datetime.now()
            )
        
        # 세션 종료
        session.is_active = False
        session.session_end_time = datetime.now()
        session.save()
    
    return session
```

---

### 5.3 테이블 번호 검증 규칙

**규칙 ID**: TABLE-NUMBER-001

**규칙**: 테이블 번호는 숫자만 허용

**검증 로직**:
```python
def validate_table_number(table_number):
    if not table_number.isdigit():
        raise ValidationError("테이블 번호는 숫자만 입력 가능합니다.")
    
    if len(table_number) > 10:
        raise ValidationError("테이블 번호는 10자리 이하로 입력해주세요.")
    
    return True
```

**에러 메시지**:
- 숫자 아님: "테이블 번호는 숫자만 입력 가능합니다."
- 길이 초과: "테이블 번호는 10자리 이하로 입력해주세요."

---

## 6. 장바구니 관리 규칙

### 6.1 장바구니 만료 규칙

**규칙 ID**: CART-EXPIRY-001

**규칙**: 장바구니는 30분 후 자동 만료 (시간 기반)

**만료 확인 로직**:
```javascript
function isCartExpired(cart) {
    if (!cart || !cart.expires_at) {
        return true;
    }
    
    const expiryTime = new Date(cart.expires_at);
    const now = new Date();
    
    return now > expiryTime;
}

function getCart() {
    const cartData = Cookies.get('cart');
    if (!cartData) {
        return { items: [], total_amount: 0 };
    }
    
    const cart = JSON.parse(cartData);
    
    // 만료 확인
    if (isCartExpired(cart)) {
        clearCart();
        return { items: [], total_amount: 0 };
    }
    
    return cart;
}
```

**만료 시간 설정**:
```javascript
function setCartExpiry() {
    const now = new Date();
    const expiryTime = new Date(now.getTime() + 30 * 60 * 1000); // 30분 후
    return expiryTime.toISOString();
}
```

---

### 6.2 장바구니 수량 규칙

**규칙 ID**: CART-QUANTITY-001

**규칙**: 장바구니 메뉴 수량은 양수만 허용, 제한 없음

**검증 로직**:
```javascript
function validateCartQuantity(quantity) {
    if (!Number.isInteger(quantity) || quantity <= 0) {
        throw new Error("수량은 1개 이상이어야 합니다.");
    }
    
    return true;
}
```

**에러 메시지**:
- 수량 0 이하: "수량은 1개 이상이어야 합니다."

---

## 7. 에러 처리 규칙

### 7.1 네트워크 에러 처리 규칙

**규칙 ID**: ERROR-NETWORK-001

**규칙**: 네트워크 에러 발생 시 사용자 친화적인 메시지 표시 및 재시도 옵션 제공

**에러 처리 로직**:
```javascript
async function handleApiCall(apiFunction) {
    try {
        const response = await apiFunction();
        return response;
    } catch (error) {
        if (error.response) {
            // 서버 응답 에러 (4xx, 5xx)
            const message = error.response.data.message || "요청 처리 중 오류가 발생했습니다.";
            showErrorMessage(message);
        } else if (error.request) {
            // 네트워크 에러 (요청 전송 실패)
            showErrorMessage(
                "네트워크 연결을 확인해주세요.",
                { showRetry: true }
            );
        } else {
            // 기타 에러
            showErrorMessage("오류가 발생했습니다. 다시 시도해주세요.");
        }
        
        // 에러 로깅
        logError(error);
        
        throw error;
    }
}
```

**에러 메시지**:
- 서버 에러: 서버에서 제공한 메시지 또는 "요청 처리 중 오류가 발생했습니다."
- 네트워크 에러: "네트워크 연결을 확인해주세요." (재시도 버튼 제공)
- 기타 에러: "오류가 발생했습니다. 다시 시도해주세요."

---

### 7.2 세션 만료 처리 규칙

**규칙 ID**: ERROR-SESSION-001

**규칙**: 16시간 후 자동 로그아웃 및 세션 만료 메시지 표시

**세션 만료 확인**:
```javascript
function checkSessionExpiry() {
    const token = Cookies.get('auth_token');
    if (!token) {
        redirectToLogin("세션이 만료되었습니다. 다시 로그인해주세요.");
        return;
    }
    
    try {
        const payload = parseJWT(token);
        const expiryTime = new Date(payload.exp * 1000);
        const now = new Date();
        
        if (now > expiryTime) {
            Cookies.remove('auth_token');
            redirectToLogin("세션이 만료되었습니다. 다시 로그인해주세요.");
        }
    } catch (error) {
        Cookies.remove('auth_token');
        redirectToLogin("유효하지 않은 세션입니다. 다시 로그인해주세요.");
    }
}
```

**에러 메시지**:
- 세션 만료: "세션이 만료되었습니다. 다시 로그인해주세요."
- 토큰 무효: "유효하지 않은 세션입니다. 다시 로그인해주세요."

---

### 7.3 주문 생성 실패 처리 규칙

**규칙 ID**: ERROR-ORDER-001

**규칙**: 주문 생성 실패 시 트랜잭션 롤백 + 사용자 알림, 장바구니 유지

**에러 처리 로직**:
```python
def create_order_with_error_handling(session_id, items):
    try:
        with transaction.atomic():
            # 주문 생성 로직
            order = create_order(session_id, items)
            return order
    except ValidationError as e:
        # 검증 에러 (품절, 잘못된 데이터 등)
        logger.warning(f"Order validation failed: {str(e)}")
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    except DatabaseError as e:
        # 데이터베이스 에러
        logger.error(f"Database error during order creation: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="주문 처리 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요."
        )
    except Exception as e:
        # 기타 에러
        logger.error(f"Unexpected error during order creation: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="주문 처리 중 오류가 발생했습니다. 관리자에게 문의하세요."
        )
```

**Frontend 에러 처리**:
```javascript
async function submitOrder() {
    try {
        const response = await createOrder(cartItems);
        
        // 성공 시 장바구니 비우기
        clearCart();
        
        // 주문 번호 표시
        showOrderSuccess(response.order_number);
        
        // 5초 후 메뉴 화면으로 리다이렉트
        setTimeout(() => {
            redirectToMenu();
        }, 5000);
    } catch (error) {
        // 실패 시 장바구니 유지
        showErrorMessage(error.message || "주문 처리 중 오류가 발생했습니다.");
        
        // 장바구니는 그대로 유지
    }
}
```

**에러 메시지**:
- 품절: "'{menu_name}' 메뉴는 현재 품절입니다."
- 데이터베이스 에러: "주문 처리 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요."
- 기타 에러: "주문 처리 중 오류가 발생했습니다. 관리자에게 문의하세요."

---

### 7.4 이미지 업로드 실패 처리 규칙

**규칙 ID**: ERROR-IMAGE-001

**규칙**: 이미지 업로드 실패 시 기본 이미지 사용

**에러 처리 로직**:
```python
def upload_menu_image(image_file):
    try:
        # 이미지 검증
        validate_menu_image(image_file)
        
        # Cloud Storage 업로드
        image_url = storage_service.upload_image(image_file, folder='menus')
        
        return image_url
    except ValidationError as e:
        # 검증 에러
        logger.warning(f"Image validation failed: {str(e)}")
        raise
    except Exception as e:
        # 업로드 실패
        logger.error(f"Image upload failed: {str(e)}")
        
        # 기본 이미지 URL 반환
        default_image_url = get_default_menu_image_url()
        logger.info(f"Using default image: {default_image_url}")
        
        return default_image_url
```

**기본 이미지 URL**:
```python
def get_default_menu_image_url():
    return "https://storage.example.com/default/menu-placeholder.png"
```

---

### 7.5 SSE 연결 끊김 처리 규칙

**규칙 ID**: ERROR-SSE-001

**규칙**: SSE 연결 끊김 시 자동 재연결 (최대 3회)

**재연결 로직**:
```javascript
class SSEConnection {
    constructor(url, maxRetries = 3) {
        this.url = url;
        this.maxRetries = maxRetries;
        this.retryCount = 0;
        this.eventSource = null;
    }
    
    connect() {
        this.eventSource = new EventSource(this.url);
        
        this.eventSource.onopen = () => {
            console.log('SSE connected');
            this.retryCount = 0;  // 연결 성공 시 재시도 카운트 리셋
        };
        
        this.eventSource.onerror = (error) => {
            console.error('SSE error:', error);
            this.eventSource.close();
            
            // 자동 재연결
            if (this.retryCount < this.maxRetries) {
                this.retryCount++;
                const delay = Math.min(1000 * Math.pow(2, this.retryCount), 10000);
                
                console.log(`Reconnecting in ${delay}ms (attempt ${this.retryCount}/${this.maxRetries})`);
                
                setTimeout(() => {
                    this.connect();
                }, delay);
            } else {
                // 최대 재시도 횟수 초과
                showErrorMessage(
                    "실시간 업데이트 연결이 끊어졌습니다. 페이지를 새로고침해주세요.",
                    { showRefresh: true }
                );
            }
        };
        
        return this.eventSource;
    }
    
    close() {
        if (this.eventSource) {
            this.eventSource.close();
        }
    }
}
```

**에러 메시지**:
- 재연결 시도 중: "연결이 끊어졌습니다. 재연결 중... (시도 {count}/{max})"
- 재연결 실패: "실시간 업데이트 연결이 끊어졌습니다. 페이지를 새로고침해주세요."

---

## 8. 데이터 검증 규칙 요약

### 8.1 필수 필드 검증

| 엔티티 | 필수 필드 | 검증 규칙 |
|--------|----------|----------|
| Store | store_identifier, name | 고유, 100자 이내 |
| Admin | username, password | 매장 내 고유, 8자 이상 |
| Table | table_number, password | 매장 내 고유, 숫자만 |
| MenuItem | name, price, category_id | 100자 이내, 양수, 존재 확인 |
| Order | session_id, items | 존재 확인, 1개 이상 |
| OrderItem | menu_id, quantity | 존재 확인, 양수 |

---

### 8.2 데이터 타입 검증

| 필드 타입 | 검증 규칙 | 예시 |
|----------|----------|------|
| UUID | 유효한 UUID v4 | `550e8400-e29b-41d4-a716-446655440000` |
| Decimal | 양수, 소수점 2자리 | `12345.67` |
| Integer | 양수 또는 0 이상 | `1`, `100` |
| String | 최대 길이 제한 | 100자, 500자 등 |
| Timestamp | ISO 8601 형식 | `2026-02-09T12:34:56Z` |
| Enum | 정의된 값만 허용 | `대기중`, `준비중`, `완료` |

---

### 8.3 비즈니스 제약 조건

| 제약 조건 | 규칙 | 에러 메시지 |
|----------|------|------------|
| 활성 세션 | 테이블당 1개만 | "테이블에 여러 개의 활성 세션이 존재합니다." |
| 주문 상태 전이 | 선형만 허용 | "'{current}'에서 '{new}'로 상태 변경이 불가능합니다." |
| 메뉴 가격 | 양수만 | "메뉴 가격은 0보다 커야 합니다." |
| 주문 아이템 | 1개 이상 | "주문할 메뉴를 선택해주세요." |
| 테이블 번호 | 숫자만 | "테이블 번호는 숫자만 입력 가능합니다." |

---

## 9. 보안 규칙

### 9.1 비밀번호 정책

**규칙 ID**: SECURITY-PASSWORD-001

**규칙**:
- 최소 8자 이상 (권장)
- bcrypt 해싱 (최소 10 rounds)
- 평문 비밀번호는 절대 저장하지 않음

---

### 9.2 JWT 토큰 보안

**규칙 ID**: SECURITY-JWT-001

**규칙**:
- 토큰은 HTTPS로만 전송
- 토큰은 HttpOnly Cookies에 저장 (XSS 방지)
- 토큰 만료 시간: 16시간
- 토큰 갱신 메커니즘 없음 (재로그인 필요)

---

### 9.3 입력 검증

**규칙 ID**: SECURITY-INPUT-001

**규칙**:
- 모든 사용자 입력은 서버 측에서 검증
- SQL Injection 방지: Prepared Statements 사용
- XSS 방지: 입력 이스케이핑
- CSRF 방지: CSRF 토큰 사용 (POST, PUT, DELETE 요청)

---

## 10. 성능 규칙

### 10.1 API 응답 시간

**규칙 ID**: PERFORMANCE-API-001

**규칙**: 95 percentile API 응답 시간 < 500ms

**모니터링**:
```python
import time

def monitor_api_performance(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        
        duration = (end_time - start_time) * 1000  # ms
        
        if duration > 500:
            logger.warning(f"Slow API: {func.__name__} took {duration:.2f}ms")
        
        return result
    
    return wrapper
```

---

### 10.2 SSE 업데이트 지연

**규칙 ID**: PERFORMANCE-SSE-001

**규칙**: 신규 주문은 2초 이내에 관리자 화면에 표시

**모니터링**:
```python
def broadcast_order_event(store_id, event_type, order_data):
    event_time = datetime.now()
    
    # SSE 이벤트 발생
    sse_service.broadcast(store_id, {
        'event': event_type,
        'data': order_data,
        'timestamp': event_time.isoformat()
    })
    
    # 지연 시간 로깅
    order_created_time = order_data.get('created_at')
    if order_created_time:
        delay = (event_time - order_created_time).total_seconds()
        if delay > 2:
            logger.warning(f"SSE delay: {delay:.2f}s for order {order_data['order_id']}")
```

---

## 11. 에러 코드 정의

### HTTP 상태 코드

| 상태 코드 | 의미 | 사용 예시 |
|----------|------|----------|
| 200 OK | 성공 | 조회, 수정, 삭제 성공 |
| 201 Created | 생성 성공 | 주문, 메뉴 생성 성공 |
| 400 Bad Request | 잘못된 요청 | 검증 실패, 잘못된 데이터 |
| 401 Unauthorized | 인증 실패 | 로그인 실패, 토큰 만료 |
| 403 Forbidden | 권한 없음 | 관리자 전용 기능 접근 |
| 404 Not Found | 리소스 없음 | 메뉴, 주문 없음 |
| 409 Conflict | 충돌 | 중복된 테이블 번호, 동시성 충돌 |
| 500 Internal Server Error | 서버 에러 | 데이터베이스 에러, 예상치 못한 에러 |

---

### 커스텀 에러 코드

| 에러 코드 | 의미 | HTTP 상태 |
|----------|------|-----------|
| AUTH_FAILED | 인증 실패 | 401 |
| TOKEN_EXPIRED | 토큰 만료 | 401 |
| PERMISSION_DENIED | 권한 없음 | 403 |
| VALIDATION_ERROR | 검증 실패 | 400 |
| MENU_NOT_FOUND | 메뉴 없음 | 404 |
| MENU_UNAVAILABLE | 메뉴 품절 | 400 |
| ORDER_NOT_FOUND | 주문 없음 | 404 |
| INVALID_STATUS_TRANSITION | 잘못된 상태 전이 | 400 |
| SESSION_NOT_FOUND | 세션 없음 | 404 |
| DUPLICATE_TABLE_NUMBER | 중복된 테이블 번호 | 409 |
| DATABASE_ERROR | 데이터베이스 에러 | 500 |
| STORAGE_ERROR | 스토리지 에러 | 500 |

---

## 12. 로깅 규칙

### 12.1 로그 레벨

| 레벨 | 사용 예시 |
|------|----------|
| DEBUG | 개발 중 디버깅 정보 |
| INFO | 일반 정보 (주문 생성, 세션 시작 등) |
| WARNING | 경고 (느린 API, SSE 지연 등) |
| ERROR | 에러 (데이터베이스 에러, 업로드 실패 등) |
| CRITICAL | 치명적 에러 (시스템 다운 등) |

---

### 12.2 로그 포맷

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# 예시
logger.info(f"Order created: {order_id}")
logger.warning(f"Slow API: {api_name} took {duration}ms")
logger.error(f"Database error: {str(error)}")
```

---

## 결론

Table Order Service의 비즈니스 규칙, 검증 로직, 제약 조건, 에러 처리 규칙이 정의되었습니다. 각 규칙은 명확한 검증 로직과 사용자 친화적인 에러 메시지를 포함하고 있으며, 보안 및 성능 고려사항이 반영되어 있습니다.

**Functional Design 완료**: 3개 아티팩트 생성 완료
- domain-entities.md
- business-logic-model.md
- business-rules.md
