# Logical Components - Table Order Service

## 개요

Table Order Service의 논리적 컴포넌트와 인프라 구성을 정의합니다.

**컴포넌트 분류**:
- 애플리케이션 컴포넌트 (Backend, Frontend)
- 인프라 컴포넌트 (Database, Storage, Web Server)
- 미들웨어 컴포넌트 (인증, 로깅, 에러 처리)
- 외부 서비스 (AWS Services)

---

## 1. 시스템 아키텍처 개요

### 1.1 전체 아키텍처

```
┌─────────────────────────────────────────────────────────────┐
│                        Internet                              │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTPS
                         ↓
┌─────────────────────────────────────────────────────────────┐
│                     AWS EC2 Instance                         │
│  ┌───────────────────────────────────────────────────────┐  │
│  │                   Nginx (Web Server)                   │  │
│  │  - HTTPS Termination (Let's Encrypt)                  │  │
│  │  - Static File Serving (Frontend)                     │  │
│  │  - Reverse Proxy (Backend API)                        │  │
│  └─────────────┬─────────────────────┬───────────────────┘  │
│                │                     │                       │
│                │ /api/*              │ /static/*             │
│                ↓                     ↓                       │
│  ┌─────────────────────┐   ┌─────────────────────┐          │
│  │   FastAPI Backend   │   │  React Frontend     │          │
│  │   (Uvicorn)         │   │  (Static Build)     │          │
│  └──────────┬──────────┘   └─────────────────────┘          │
│             │                                                │
└─────────────┼────────────────────────────────────────────────┘
              │
              │ PostgreSQL Protocol
              ↓
┌─────────────────────────────────────────────────────────────┐
│                   AWS RDS PostgreSQL                         │
│  - Database: table_order_db                                  │
│  - Instance: t3.micro                                        │
│  - Storage: 20GB SSD                                         │
└─────────────────────────────────────────────────────────────┘

              │
              │ S3 API
              ↓
┌─────────────────────────────────────────────────────────────┐
│                      AWS S3 Bucket                           │
│  - Menu Images                                               │
│  - Static Assets (optional)                                  │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. 애플리케이션 컴포넌트

### 2.1 Backend 컴포넌트 (FastAPI)

**역할**: API 서버, 비즈니스 로직 처리

**기술 스택**:
- FastAPI 0.100+
- Uvicorn (ASGI 서버)
- Python 3.11+

**주요 모듈**:
```
backend/
├── main.py                 # 애플리케이션 진입점
├── api/                    # API 라우터
│   ├── customer.py         # 고객 API
│   └── admin.py            # 관리자 API
├── services/               # 비즈니스 로직
│   ├── auth_service.py
│   ├── order_service.py
│   ├── menu_service.py
│   └── sse_service.py
├── models/                 # 데이터 모델 (SQLAlchemy)
│   ├── store.py
│   ├── table.py
│   ├── order.py
│   └── menu.py
├── schemas/                # Pydantic 스키마
│   ├── order.py
│   └── menu.py
├── middleware/             # 미들웨어
│   ├── auth.py
│   ├── logging.py
│   └── error_handler.py
└── config/                 # 설정
    ├── base.py
    ├── development.py
    └── production.py
```

**포트**: 8000 (내부)

**프로세스 관리**: systemd

---

### 2.2 Frontend 컴포넌트 (React)

**역할**: 사용자 인터페이스

**기술 스택**:
- React 18+
- Vite (빌드 도구)
- Tailwind CSS

**주요 모듈**:
```
frontend/
├── src/
│   ├── pages/              # 페이지 컴포넌트
│   │   ├── customer/
│   │   │   ├── MenuPage.jsx
│   │   │   ├── CartPage.jsx
│   │   │   └── OrdersPage.jsx
│   │   └── admin/
│   │       ├── DashboardPage.jsx
│   │       ├── TablesPage.jsx
│   │       └── MenusPage.jsx
│   ├── components/         # 재사용 컴포넌트
│   │   ├── MenuCard.jsx
│   │   ├── OrderCard.jsx
│   │   └── Spinner.jsx
│   ├── services/           # API 클라이언트
│   │   ├── api.js
│   │   └── sse.js
│   ├── hooks/              # Custom Hooks
│   │   ├── useAuth.js
│   │   └── useOrders.js
│   └── utils/              # 유틸리티
│       ├── auth.js
│       └── format.js
└── public/                 # 정적 파일
    └── images/
```

**빌드 결과**: `/dist` (정적 파일)

**배포 위치**: Nginx `/var/www/html`

---

## 3. 인프라 컴포넌트

### 3.1 Web Server (Nginx)

**역할**: 
- HTTPS 종료 (SSL/TLS)
- 정적 파일 서빙
- 리버스 프록시 (Backend API)

**설정** (`/etc/nginx/sites-available/table-order`):
```nginx
server {
    listen 80;
    server_name example.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name example.com;

    # SSL 인증서 (Let's Encrypt)
    ssl_certificate /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;

    # Frontend (정적 파일)
    location / {
        root /var/www/html;
        try_files $uri $uri/ /index.html;
    }

    # Backend API (리버스 프록시)
    location /api/ {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # SSE (Server-Sent Events)
    location /api/admin/orders/stream {
        proxy_pass http://localhost:8000;
        proxy_set_header Connection '';
        proxy_http_version 1.1;
        chunked_transfer_encoding off;
        proxy_buffering off;
        proxy_cache off;
    }
}
```

**포트**: 80 (HTTP), 443 (HTTPS)

---

### 3.2 Database (AWS RDS PostgreSQL)

**역할**: 데이터 저장 및 관리

**사양**:
- 인스턴스: t3.micro
- vCPU: 2
- 메모리: 1GB
- 스토리지: 20GB SSD
- 버전: PostgreSQL 14+

**연결 정보**:
```python
DATABASE_URL = "postgresql://username:password@rds-endpoint:5432/table_order_db"
```

**연결 풀 설정**:
- 최소 연결: 5
- 최대 연결: 20
- 연결 타임아웃: 30초
- 연결 재사용: 1시간

**백업**:
- 자동 백업: 비활성화 (초기 단계)
- 향후: 일일 백업 활성화

---

### 3.3 Storage (AWS S3)

**역할**: 메뉴 이미지 저장

**버킷 이름**: `table-order-service-images`

**버킷 정책**:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadGetObject",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::table-order-service-images/*"
    }
  ]
}
```

**CORS 설정**:
```json
[
  {
    "AllowedHeaders": ["*"],
    "AllowedMethods": ["GET", "PUT", "POST"],
    "AllowedOrigins": ["https://example.com"],
    "ExposeHeaders": []
  }
]
```

**이미지 경로 구조**:
```
s3://table-order-service-images/
├── menus/
│   ├── {store_id}/
│   │   ├── {menu_id}.jpg
│   │   └── {menu_id}.png
└── default/
    └── default-menu.png
```

---

## 4. 미들웨어 컴포넌트

### 4.1 인증 미들웨어

**역할**: JWT 토큰 검증 및 사용자 인증

**구현** (FastAPI):
```python
from fastapi import Request, HTTPException
from jose import jwt, JWTError

async def auth_middleware(request: Request, call_next):
    # Cookies에서 토큰 추출
    token = request.cookies.get("auth_token")
    
    if not token:
        raise HTTPException(status_code=401, detail="인증 토큰이 없습니다")
    
    try:
        # 토큰 검증
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        request.state.user_id = payload.get("user_id")
        request.state.user_type = payload.get("user_type")
        request.state.store_id = payload.get("store_id")
    except JWTError:
        raise HTTPException(status_code=401, detail="유효하지 않은 토큰입니다")
    
    response = await call_next(request)
    return response
```

**적용 대상**:
- 모든 `/api/customer/*` 엔드포인트
- 모든 `/api/admin/*` 엔드포인트 (로그인 제외)

---

### 4.2 로깅 미들웨어

**역할**: 요청/응답 로깅, 성능 측정

**구현** (FastAPI):
```python
import time
import uuid
from fastapi import Request

async def logging_middleware(request: Request, call_next):
    # Request ID 생성
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id
    
    # 요청 시작 로깅
    logger.info(
        f"Request started: {request_id} "
        f"{request.method} {request.url.path}"
    )
    
    # 시간 측정 시작
    start_time = time.time()
    
    # 요청 처리
    response = await call_next(request)
    
    # 시간 측정 종료
    duration = time.time() - start_time
    
    # 응답 로깅
    logger.info(
        f"Request completed: {request_id} "
        f"Status: {response.status_code} "
        f"Duration: {duration:.3f}s"
    )
    
    # Response 헤더에 Request ID 추가
    response.headers["X-Request-ID"] = request_id
    
    return response
```

---

### 4.3 에러 처리 미들웨어

**역할**: 전역 에러 처리 및 표준화된 에러 응답

**구현** (FastAPI):
```python
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from datetime import datetime

async def error_handler_middleware(request: Request, call_next):
    try:
        response = await call_next(request)
        return response
    except HTTPException as e:
        # HTTP 예외 처리
        return JSONResponse(
            status_code=e.status_code,
            content={
                "error_code": f"HTTP_{e.status_code}",
                "message": e.detail,
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "path": request.url.path
            }
        )
    except Exception as e:
        # 예상치 못한 에러 처리
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={
                "error_code": "SYSTEM_001",
                "message": "서버 내부 오류가 발생했습니다",
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "path": request.url.path
            }
        )
```

---

### 4.4 CORS 미들웨어

**역할**: Cross-Origin Resource Sharing 처리

**구현** (FastAPI):
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://example.com",      # 프로덕션
        "http://localhost:3000"     # 개발
    ],
    allow_credentials=True,  # Cookies 허용
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)
```

---

## 5. 외부 서비스 통합

### 5.1 AWS Services

#### 5.1.1 AWS EC2
- **역할**: 애플리케이션 호스팅
- **인스턴스 타입**: t3.small
- **OS**: Ubuntu 22.04 LTS
- **보안 그룹**:
  - 인바운드: 22 (SSH), 80 (HTTP), 443 (HTTPS)
  - 아웃바운드: 모두 허용

#### 5.1.2 AWS RDS
- **역할**: 데이터베이스 호스팅
- **엔진**: PostgreSQL 14+
- **인스턴스 타입**: t3.micro
- **보안 그룹**:
  - 인바운드: 5432 (PostgreSQL, EC2에서만)
  - 아웃바운드: 모두 허용

#### 5.1.3 AWS S3
- **역할**: 이미지 스토리지
- **버킷**: table-order-service-images
- **액세스**: Public Read, Private Write
- **SDK**: boto3 (Python)

#### 5.1.4 AWS Secrets Manager (프로덕션)
- **역할**: 환경 변수 관리
- **시크릿 이름**: `table-order-service/prod`
- **시크릿 내용**:
  ```json
  {
    "DATABASE_URL": "postgresql://...",
    "JWT_SECRET": "...",
    "AWS_ACCESS_KEY_ID": "...",
    "AWS_SECRET_ACCESS_KEY": "..."
  }
  ```

#### 5.1.5 AWS CloudWatch
- **역할**: 모니터링 및 로깅
- **메트릭**:
  - EC2: CPU, 메모리, 디스크, 네트워크
  - RDS: 연결 수, 쿼리 성능, 스토리지
- **로그 그룹** (선택사항):
  - `/aws/ec2/table-order-service`
  - `/aws/rds/table-order-service`

---

### 5.2 Let's Encrypt

**역할**: SSL/TLS 인증서 발급

**설치** (Certbot):
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d example.com
```

**자동 갱신**:
```bash
sudo certbot renew --dry-run
```

**Cron Job**:
```
0 0 * * * certbot renew --quiet
```

---

## 6. 컴포넌트 간 통신

### 6.1 Frontend ↔ Backend

**프로토콜**: HTTPS

**통신 방식**:
- REST API (JSON)
- SSE (Server-Sent Events)

**인증**: JWT 토큰 (HTTP-only Cookies)

**예시**:
```javascript
// Frontend (Axios)
const response = await axios.post('/api/customer/orders', orderData, {
  withCredentials: true  // Cookies 포함
});
```

---

### 6.2 Backend ↔ Database

**프로토콜**: PostgreSQL Protocol (TCP/IP)

**연결 방식**: Connection Pooling (SQLAlchemy)

**예시**:
```python
# Backend (SQLAlchemy)
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine(DATABASE_URL, pool_size=5, max_overflow=15)
SessionLocal = sessionmaker(bind=engine)

# 세션 사용
with SessionLocal() as session:
    orders = session.query(Order).all()
```

---

### 6.3 Backend ↔ S3

**프로토콜**: HTTPS (S3 API)

**SDK**: boto3

**예시**:
```python
# Backend (boto3)
import boto3

s3_client = boto3.client('s3')

# 이미지 업로드
s3_client.upload_fileobj(
    image_file,
    'table-order-service-images',
    f'menus/{store_id}/{menu_id}.jpg'
)

# 이미지 URL 생성
image_url = f"https://table-order-service-images.s3.amazonaws.com/menus/{store_id}/{menu_id}.jpg"
```

---

## 7. 배포 아키텍처

### 7.1 배포 프로세스

```
┌─────────────────┐
│  Developer      │
│  (Local)        │
└────────┬────────┘
         │
         │ git push
         ↓
┌─────────────────┐
│  GitHub         │
│  Repository     │
└────────┬────────┘
         │
         │ GitHub Actions
         ↓
┌─────────────────┐
│  CI/CD Pipeline │
│  - Lint         │
│  - Test         │
│  - Build        │
└────────┬────────┘
         │
         │ Manual Deploy
         ↓
┌─────────────────┐
│  AWS EC2        │
│  - rsync        │
│  - systemctl    │
└─────────────────┘
```

---

### 7.2 배포 스크립트

**Backend 배포** (`deploy-backend.sh`):
```bash
#!/bin/bash

# 1. 코드 복사
rsync -avz --exclude='.git' --exclude='venv' \
  ./backend/ user@ec2-instance:/opt/table-order-service/backend/

# 2. 의존성 설치
ssh user@ec2-instance "cd /opt/table-order-service/backend && \
  source venv/bin/activate && \
  pip install -r requirements.txt"

# 3. 데이터베이스 마이그레이션
ssh user@ec2-instance "cd /opt/table-order-service/backend && \
  source venv/bin/activate && \
  alembic upgrade head"

# 4. 서비스 재시작
ssh user@ec2-instance "sudo systemctl restart table-order-backend"
```

**Frontend 배포** (`deploy-frontend.sh`):
```bash
#!/bin/bash

# 1. 빌드
cd frontend
npm run build

# 2. 빌드 결과 복사
rsync -avz --delete ./dist/ user@ec2-instance:/var/www/html/

# 3. Nginx 재시작
ssh user@ec2-instance "sudo systemctl reload nginx"
```

---

## 8. 모니터링 및 로깅

### 8.1 로그 수집

**Backend 로그**:
- 위치: `/var/log/table-order-service/backend.log`
- 로테이션: 일일 (7일 보관)
- 형식: Plain Text

**Nginx 로그**:
- 액세스 로그: `/var/log/nginx/access.log`
- 에러 로그: `/var/log/nginx/error.log`
- 로테이션: 일일 (7일 보관)

---

### 8.2 메트릭 수집

**AWS CloudWatch**:
- EC2 메트릭: CPU, 메모리, 디스크, 네트워크
- RDS 메트릭: 연결 수, 쿼리 성능, 스토리지

**애플리케이션 메트릭**:
- API 응답 시간 (로그에서 추출)
- 에러 발생 빈도 (로그에서 추출)

---

## 9. 보안 구성

### 9.1 네트워크 보안

**AWS Security Groups**:

**EC2 Security Group**:
- 인바운드:
  - 22 (SSH): 관리자 IP만
  - 80 (HTTP): 모든 IP
  - 443 (HTTPS): 모든 IP
- 아웃바운드: 모두 허용

**RDS Security Group**:
- 인바운드:
  - 5432 (PostgreSQL): EC2 Security Group만
- 아웃바운드: 모두 허용

---

### 9.2 애플리케이션 보안

**HTTPS 강제**:
- HTTP → HTTPS 리다이렉트 (Nginx)
- HSTS 헤더 설정

**JWT 토큰 보안**:
- HTTP-only Cookies
- Secure 플래그 (HTTPS만)
- SameSite=Strict (CSRF 방지)

**SQL Injection 방지**:
- ORM 사용 (SQLAlchemy)
- 입력 검증 (Pydantic)

---

## 10. 확장 고려사항

### 10.1 수평 확장 (향후)

**로드 밸런서 추가**:
```
Internet
    ↓
AWS ALB (Application Load Balancer)
    ↓
┌─────────┬─────────┬─────────┐
│ EC2 #1  │ EC2 #2  │ EC2 #3  │
└─────────┴─────────┴─────────┘
    ↓
AWS RDS (Read Replica 추가)
```

**세션 관리**:
- JWT 토큰 (Stateless) → 로드 밸런서 호환
- SSE 연결: Sticky Session 필요

---

### 10.2 캐싱 추가 (향후)

**Redis 도입**:
```
Backend
    ↓
┌─────────┬─────────┐
│  Redis  │   RDS   │
└─────────┴─────────┘
```

**캐싱 대상**:
- 메뉴 데이터
- 카테고리 데이터
- 세션 데이터 (선택사항)

---

## 결론

Table Order Service의 논리적 컴포넌트와 인프라 구성이 정의되었습니다. 소규모 서비스에 적합한 단순한 아키텍처로, 단일 EC2 인스턴스에서 모든 애플리케이션 컴포넌트를 실행하며, AWS RDS와 S3를 외부 서비스로 사용합니다.

**핵심 컴포넌트**:
- 애플리케이션: FastAPI Backend + React Frontend
- 인프라: Nginx + AWS EC2 + RDS + S3
- 미들웨어: 인증, 로깅, 에러 처리, CORS
- 외부 서비스: AWS Services + Let's Encrypt

**다음 단계**: Infrastructure Design (선택사항) 또는 Code Generation
