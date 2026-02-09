# NFR Design Patterns - Table Order Service

## 개요

Table Order Service의 NFR 요구사항을 구현하기 위한 설계 패턴을 정의합니다.

**설계 원칙**:
- 단순성 우선 (소규모 서비스)
- 검증된 패턴 사용
- 유지보수 용이성
- 향후 확장 가능성 고려

---

## 1. 에러 처리 및 복원력 패턴 (Resilience Patterns)

### 1.1 표준화된 API 에러 응답

**패턴**: Standard Error Response

**구조**:
```json
{
  "error_code": "ORDER_001",
  "message": "주문 생성에 실패했습니다",
  "timestamp": "2026-02-09T12:34:56Z",
  "path": "/api/customer/orders"
}
```

**에러 코드 체계**:
- `AUTH_xxx`: 인증/권한 관련 에러
- `ORDER_xxx`: 주문 관련 에러
- `MENU_xxx`: 메뉴 관련 에러
- `SESSION_xxx`: 세션 관련 에러
- `SYSTEM_xxx`: 시스템 에러

**HTTP 상태 코드 매핑**:
- 400 Bad Request: 잘못된 요청
- 401 Unauthorized: 인증 실패
- 403 Forbidden: 권한 없음
- 404 Not Found: 리소스 없음
- 409 Conflict: 동시성 충돌
- 500 Internal Server Error: 서버 에러

**구현 예시** (FastAPI):
```python
from fastapi import HTTPException
from datetime import datetime

class StandardError(HTTPException):
    def __init__(self, status_code: int, error_code: str, message: str):
        self.status_code = status_code
        self.detail = {
            "error_code": error_code,
            "message": message,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "path": request.url.path
        }
```

---

### 1.2 데이터베이스 연결 재시도 패턴

**패턴**: Retry with Exponential Backoff

**설정**:
- 최대 재시도 횟수: 3회
- 초기 대기 시간: 100ms
- 백오프 배수: 2 (100ms → 200ms → 400ms)
- 최대 대기 시간: 1초

**구현 예시**:
```python
import time
from functools import wraps

def retry_on_db_error(max_retries=3, initial_delay=0.1, backoff=2):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            delay = initial_delay
            for attempt in range(max_retries):
                try:
                    return await func(*args, **kwargs)
                except DatabaseError as e:
                    if attempt == max_retries - 1:
                        raise
                    logger.warning(f"DB error, retrying in {delay}s: {e}")
                    await asyncio.sleep(delay)
                    delay = min(delay * backoff, 1.0)
        return wrapper
    return decorator
```

**적용 대상**:
- 데이터베이스 연결 실패
- 일시적인 네트워크 오류
- 트랜잭션 타임아웃

---

### 1.3 외부 서비스 Fallback 패턴

**패턴**: Fallback with Default Value

**시나리오**: 이미지 업로드 실패 시 기본 이미지 사용

**구현 예시**:
```python
async def upload_menu_image(image_file):
    try:
        # Cloud Storage에 이미지 업로드 시도
        image_url = await cloud_storage.upload(image_file)
        return image_url
    except CloudStorageError as e:
        # 업로드 실패 시 기본 이미지 URL 반환
        logger.warning(f"Image upload failed, using default: {e}")
        return DEFAULT_MENU_IMAGE_URL
```

**기본 이미지 URL**:
- `/static/images/default-menu.png` (로컬 저장)
- 또는 CDN URL

**사용자 알림**:
- 메뉴 등록은 성공
- "이미지 업로드 실패, 기본 이미지 사용됨" 메시지 표시

---

### 1.4 SSE 자동 재연결 패턴

**패턴**: Auto Reconnect with Exponential Backoff

**설정**:
- 최대 재시도 횟수: 3회
- 초기 대기 시간: 1초
- 백오프 배수: 2 (1s → 2s → 4s)

**구현 예시** (Frontend):
```javascript
class SSEConnection {
  constructor(url, maxRetries = 3) {
    this.url = url;
    this.maxRetries = maxRetries;
    this.retryCount = 0;
    this.connect();
  }

  connect() {
    this.eventSource = new EventSource(this.url);
    
    this.eventSource.onopen = () => {
      console.log('SSE connected');
      this.retryCount = 0;
    };
    
    this.eventSource.onerror = () => {
      this.eventSource.close();
      if (this.retryCount < this.maxRetries) {
        const delay = Math.pow(2, this.retryCount) * 1000;
        console.log(`SSE reconnecting in ${delay}ms...`);
        setTimeout(() => this.connect(), delay);
        this.retryCount++;
      } else {
        console.error('SSE max retries reached');
        this.showReconnectMessage();
      }
    };
  }

  showReconnectMessage() {
    // 사용자에게 재연결 안내 메시지 표시
    alert('실시간 연결이 끊겼습니다. 페이지를 새로고침해주세요.');
  }
}
```

---

## 2. 성능 최적화 패턴 (Performance Patterns)

### 2.1 Eager Loading 패턴

**패턴**: Eager Loading with JOIN

**목적**: N+1 쿼리 문제 해결

**구현 예시** (SQLAlchemy):
```python
from sqlalchemy.orm import joinedload

# N+1 쿼리 발생 (나쁜 예)
orders = session.query(Order).all()
for order in orders:
    print(order.items)  # 각 주문마다 쿼리 실행

# Eager Loading (좋은 예)
orders = session.query(Order).options(
    joinedload(Order.items)
).all()
for order in orders:
    print(order.items)  # 추가 쿼리 없음
```

**적용 대상**:
- 주문 + 주문 아이템 조회
- 메뉴 + 카테고리 조회
- 테이블 + 세션 조회

---

### 2.2 캐싱 전략

**결정**: 캐싱 없음 (초기 단계)

**근거**:
- 소규모 서비스로 데이터베이스 성능 충분
- 캐싱 복잡도 증가 방지
- 데이터 일관성 유지 용이

**향후 고려사항**:
- 메뉴 데이터 캐싱 (Redis)
- 카테고리 데이터 캐싱
- 캐시 무효화 전략

---

### 2.3 페이지네이션 전략

**결정**: 페이지네이션 없음 (초기 단계)

**근거**:
- 주문 수가 적음 (세션당 최대 20-30개)
- 모든 주문을 한 화면에 표시
- 페이지네이션 복잡도 증가 방지

**향후 고려사항**:
- 주문 이력 조회 시 페이지네이션 추가
- Offset-based 또는 Cursor-based

---

## 3. 보안 패턴 (Security Patterns)

### 3.1 JWT 토큰 저장 패턴

**패턴**: HTTP-only Cookies

**설정**:
```python
response.set_cookie(
    key="auth_token",
    value=jwt_token,
    httponly=True,  # JavaScript 접근 불가
    secure=True,    # HTTPS만 전송
    samesite="strict",  # CSRF 방지
    max_age=16 * 3600  # 16시간
)
```

**장점**:
- XSS 공격 방지 (JavaScript 접근 불가)
- CSRF 방지 (SameSite 속성)
- 자동 전송 (매 요청마다)

**단점**:
- CORS 설정 필요
- 서브도메인 간 공유 어려움

---

### 3.2 CORS 정책

**패턴**: Whitelist-based CORS

**설정** (FastAPI):
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://example.com",  # 프로덕션 도메인
        "http://localhost:3000"  # 개발 환경
    ],
    allow_credentials=True,  # Cookies 허용
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)
```

**환경별 설정**:
- 개발: `http://localhost:3000`
- 프로덕션: `https://example.com`

---

### 3.3 Rate Limiting

**결정**: Rate Limiting 없음 (초기 단계)

**근거**:
- 소규모 서비스로 남용 위험 낮음
- 인증된 사용자만 접근
- 초기 복잡도 증가 방지

**향후 고려사항**:
- IP 기반 Rate Limiting (예: 100 req/min)
- 사용자별 Rate Limiting

---

### 3.4 SQL Injection 방지 패턴

**패턴**: ORM + Input Validation

**구현**:
1. **ORM 사용** (SQLAlchemy)
   - Raw SQL 금지
   - 파라미터화된 쿼리 자동 생성

2. **입력 검증** (Pydantic)
   ```python
   from pydantic import BaseModel, validator
   
   class OrderCreate(BaseModel):
       session_id: UUID
       items: List[OrderItemCreate]
       
       @validator('items')
       def validate_items(cls, v):
           if not v:
               raise ValueError('주문 아이템이 비어있습니다')
           return v
   ```

3. **화이트리스트 검증**
   - 허용된 값만 수용
   - 예: 주문 상태는 ['대기중', '준비중', '완료']만 허용

---

## 4. 로깅 및 모니터링 패턴 (Logging & Monitoring Patterns)

### 4.1 로그 레벨 전략

**프로덕션 환경**: INFO 레벨

**로그 레벨별 사용**:
- **DEBUG**: 개발 환경에서만 사용
- **INFO**: 일반 정보 (요청, 응답, 비즈니스 이벤트)
- **WARNING**: 경고 (재시도, Fallback 사용)
- **ERROR**: 에러 (예외, 실패)
- **CRITICAL**: 치명적 에러 (서비스 중단)

**구현 예시**:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# 사용 예시
logger.info(f"Order created: {order_id}")
logger.warning(f"Image upload failed, using default")
logger.error(f"Database error: {e}", exc_info=True)
```

---

### 4.2 구조화된 로깅

**결정**: Plain Text 로깅 (초기 단계)

**형식**:
```
2026-02-09 12:34:56 - app.orders - INFO - Order created: order_id=123
```

**향후 고려사항**:
- JSON 로깅 (프로덕션)
- 로그 집계 도구 (ELK Stack)

---

### 4.3 요청 추적 패턴

**패턴**: Request ID

**구현** (FastAPI Middleware):
```python
import uuid
from starlette.middleware.base import BaseHTTPMiddleware

class RequestIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        request_id = str(uuid.uuid4())
        request.state.request_id = request_id
        
        logger.info(f"Request started: {request_id} {request.method} {request.url}")
        
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        
        logger.info(f"Request completed: {request_id}")
        return response
```

**사용**:
- 각 요청에 고유 ID 부여
- 로그에 Request ID 포함
- 응답 헤더에 Request ID 반환

---

### 4.4 성능 메트릭 수집 패턴

**패턴**: Response Time Logging

**구현** (FastAPI Middleware):
```python
import time

class PerformanceMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start_time = time.time()
        response = await call_next(request)
        duration = time.time() - start_time
        
        logger.info(
            f"Request: {request.method} {request.url.path} "
            f"Status: {response.status_code} "
            f"Duration: {duration:.3f}s"
        )
        
        return response
```

**메트릭**:
- API 응답 시간
- HTTP 상태 코드
- 요청 경로

---

## 5. 데이터 관리 패턴 (Data Management Patterns)

### 5.1 데이터베이스 연결 풀 패턴

**패턴**: Connection Pooling

**설정** (SQLAlchemy):
```python
from sqlalchemy import create_engine

engine = create_engine(
    DATABASE_URL,
    pool_size=5,        # 최소 연결 수
    max_overflow=15,    # 추가 연결 수 (최대 20개)
    pool_timeout=30,    # 연결 대기 시간 (초)
    pool_recycle=3600,  # 연결 재사용 시간 (1시간)
)
```

**근거**:
- 최소 5개 연결: 기본 요청 처리
- 최대 20개 연결: 피크 시간 대응
- 1시간 재사용: 장시간 연결 방지

---

### 5.2 트랜잭션 격리 수준

**설정**: Read Committed (PostgreSQL 기본값)

**특징**:
- 커밋된 데이터만 읽기
- Dirty Read 방지
- Non-repeatable Read 허용

**구현** (SQLAlchemy):
```python
from sqlalchemy.orm import Session

with Session(engine) as session:
    with session.begin():
        # 트랜잭션 내 작업
        order = Order(...)
        session.add(order)
        # 자동 커밋
```

---

### 5.3 데이터 삭제 전략

**결정**: Hard Delete (물리적 삭제)

**근거**:
- 소규모 서비스로 데이터 복구 필요성 낮음
- 데이터베이스 용량 절감
- 쿼리 단순화

**예외**:
- OrderHistory는 삭제하지 않음 (영구 보관)

**향후 고려사항**:
- 중요 데이터는 Soft Delete 적용
- `deleted_at` 컬럼 추가

---

## 6. 배포 및 환경 관리 패턴 (Deployment Patterns)

### 6.1 환경 변수 관리 패턴

**패턴**: Hybrid (개발 .env, 프로덕션 AWS Secrets Manager)

**개발 환경** (.env):
```env
DATABASE_URL=postgresql://user:pass@localhost/dbname
JWT_SECRET=dev-secret-key
AWS_ACCESS_KEY_ID=dev-key
AWS_SECRET_ACCESS_KEY=dev-secret
```

**프로덕션 환경** (AWS Secrets Manager):
```python
import boto3
import json

def get_secret(secret_name):
    client = boto3.client('secretsmanager')
    response = client.get_secret_value(SecretId=secret_name)
    return json.loads(response['SecretString'])

secrets = get_secret('table-order-service/prod')
DATABASE_URL = secrets['DATABASE_URL']
JWT_SECRET = secrets['JWT_SECRET']
```

---

### 6.2 설정 파일 관리 패턴

**패턴**: Environment-based Configuration

**구조**:
```
config/
├── __init__.py
├── base.py       # 공통 설정
├── development.py  # 개발 환경
└── production.py   # 프로덕션 환경
```

**구현** (base.py):
```python
from pydantic import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Table Order Service"
    DEBUG: bool = False
    DATABASE_URL: str
    JWT_SECRET: str
    JWT_EXPIRATION_HOURS: int = 16
    
    class Config:
        env_file = ".env"
```

**구현** (development.py):
```python
from .base import Settings

class DevelopmentSettings(Settings):
    DEBUG: bool = True
    LOG_LEVEL: str = "DEBUG"
```

**구현** (production.py):
```python
from .base import Settings

class ProductionSettings(Settings):
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"
```

---

### 6.3 헬스 체크 패턴

**패턴**: Detailed Health Check

**엔드포인트**: `/health`

**구현** (FastAPI):
```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health_check():
    health_status = {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "checks": {}
    }
    
    # 데이터베이스 연결 확인
    try:
        await database.execute("SELECT 1")
        health_status["checks"]["database"] = "healthy"
    except Exception as e:
        health_status["status"] = "unhealthy"
        health_status["checks"]["database"] = f"unhealthy: {str(e)}"
    
    # Cloud Storage 연결 확인
    try:
        await cloud_storage.ping()
        health_status["checks"]["storage"] = "healthy"
    except Exception as e:
        health_status["checks"]["storage"] = f"unhealthy: {str(e)}"
    
    return health_status
```

**응답 예시**:
```json
{
  "status": "healthy",
  "timestamp": "2026-02-09T12:34:56Z",
  "checks": {
    "database": "healthy",
    "storage": "healthy"
  }
}
```

---

## 7. Frontend 패턴 (Frontend Patterns)

### 7.1 API 에러 처리 패턴

**패턴**: Toast Notification

**구현** (React):
```javascript
import { toast } from 'react-toastify';

async function createOrder(orderData) {
  try {
    const response = await axios.post('/api/customer/orders', orderData);
    toast.success('주문이 완료되었습니다');
    return response.data;
  } catch (error) {
    const errorMessage = error.response?.data?.message || '주문 생성에 실패했습니다';
    toast.error(errorMessage);
    throw error;
  }
}
```

**Toast 설정**:
- 위치: 상단 중앙
- 자동 닫기: 3초
- 타입: success, error, warning, info

---

### 7.2 로딩 상태 관리 패턴

**패턴**: Spinner

**구현** (React):
```javascript
function OrderList() {
  const [loading, setLoading] = useState(false);
  const [orders, setOrders] = useState([]);

  useEffect(() => {
    async function fetchOrders() {
      setLoading(true);
      try {
        const response = await axios.get('/api/customer/orders');
        setOrders(response.data);
      } catch (error) {
        toast.error('주문 목록을 불러오는데 실패했습니다');
      } finally {
        setLoading(false);
      }
    }
    fetchOrders();
  }, []);

  if (loading) {
    return <Spinner />;
  }

  return <div>{/* 주문 목록 */}</div>;
}
```

**Spinner 컴포넌트**:
- 전체 화면 오버레이
- 중앙 정렬
- 반투명 배경

---

### 7.3 폼 검증 패턴

**패턴**: Client-side + Server-side Validation

**클라이언트 검증** (React):
```javascript
function MenuForm() {
  const [errors, setErrors] = useState({});

  function validateForm(data) {
    const newErrors = {};
    
    if (!data.name) {
      newErrors.name = '메뉴명을 입력해주세요';
    }
    
    if (!data.price || data.price <= 0) {
      newErrors.price = '가격은 0보다 커야 합니다';
    }
    
    return newErrors;
  }

  async function handleSubmit(e) {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = Object.fromEntries(formData);
    
    // 클라이언트 검증
    const validationErrors = validateForm(data);
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }
    
    // 서버 요청
    try {
      await axios.post('/api/admin/menus', data);
      toast.success('메뉴가 등록되었습니다');
    } catch (error) {
      // 서버 검증 에러 처리
      if (error.response?.data?.errors) {
        setErrors(error.response.data.errors);
      }
    }
  }

  return <form onSubmit={handleSubmit}>{/* 폼 필드 */}</form>;
}
```

**서버 검증** (FastAPI):
```python
from pydantic import BaseModel, validator

class MenuCreate(BaseModel):
    name: str
    price: float
    description: str
    category_id: UUID
    
    @validator('name')
    def validate_name(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('메뉴명을 입력해주세요')
        return v
    
    @validator('price')
    def validate_price(cls, v):
        if v <= 0:
            raise ValueError('가격은 0보다 커야 합니다')
        return v
```

---

## 결론

Table Order Service의 NFR 설계 패턴이 정의되었습니다. 각 패턴은 NFR 요구사항을 충족하며, 소규모 서비스에 적합한 단순하고 검증된 패턴을 선택했습니다.

**핵심 패턴**:
- 에러 처리: Standard 에러 응답, 재시도, Fallback
- 성능: Eager Loading, 캐싱 없음
- 보안: HTTP-only Cookies, Whitelist CORS, ORM + 검증
- 로깅: INFO 레벨, Request ID, 응답 시간
- 데이터 관리: 연결 풀, Read Committed, Hard Delete
- 배포: Hybrid 환경 변수, 환경별 설정, Detailed 헬스 체크
- Frontend: Toast, Spinner, 양쪽 검증

**다음 단계**: Logical Components 정의 (인프라 컴포넌트, 미들웨어, 외부 서비스 통합)
