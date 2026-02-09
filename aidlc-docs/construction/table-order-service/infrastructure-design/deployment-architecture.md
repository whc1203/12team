# Deployment Architecture - Table Order Service

## 개요

Table Order Service의 배포 아키텍처와 배포 프로세스를 정의합니다.

**배포 전략**:
- 단순한 배포 프로세스
- 수동 배포 (초기 단계)
- GitHub Actions CI/CD
- 무중단 배포 (향후)

---

## 1. 배포 환경

### 1.1 환경 구성

**환경 목록**:
1. Development (개발)
2. Production (프로덕션)

**환경별 설정**:

| 항목 | Development | Production |
|------|-------------|------------|
| 도메인 | localhost:3000 | example.com |
| Backend URL | http://localhost:8000 | https://example.com/api |
| 데이터베이스 | 로컬 PostgreSQL | AWS RDS |
| 스토리지 | 로컬 파일 시스템 | AWS S3 |
| HTTPS | 선택사항 | 필수 |
| 로그 레벨 | DEBUG | INFO |
| 에러 추적 | 콘솔 출력 | 파일 로깅 |

---

## 2. 배포 아키텍처

### 2.1 전체 배포 흐름

```
┌─────────────────┐
│  Developer      │
│  (Local)        │
└────────┬────────┘
         │
         │ 1. git push
         ↓
┌─────────────────┐
│  GitHub         │
│  Repository     │
│  (main branch)  │
└────────┬────────┘
         │
         │ 2. GitHub Actions Trigger
         ↓
┌─────────────────────────────────────┐
│  GitHub Actions (CI/CD Pipeline)    │
│  ┌───────────────────────────────┐  │
│  │  1. Checkout Code             │  │
│  │  2. Run Linter (Pylint, ESLint)│ │
│  │  3. Run Tests (pytest, Jest)  │  │
│  │  4. Build Frontend (npm build)│  │
│  └───────────────────────────────┘  │
└────────┬────────────────────────────┘
         │
         │ 3. Manual Deploy (if tests pass)
         ↓
┌─────────────────────────────────────┐
│  Deployment Script (deploy.sh)      │
│  ┌───────────────────────────────┐  │
│  │  1. rsync Backend Code        │  │
│  │  2. rsync Frontend Build      │  │
│  │  3. Install Dependencies      │  │
│  │  4. Run DB Migrations         │  │
│  │  5. Restart Services          │  │
│  └───────────────────────────────┘  │
└────────┬────────────────────────────┘
         │
         │ 4. Deploy to Server
         ↓
┌─────────────────────────────────────┐
│  AWS EC2 Instance                   │
│  ┌───────────────────────────────┐  │
│  │  Nginx + FastAPI + React      │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```

---

### 2.2 배포 컴포넌트

**소스 코드 저장소**:
- GitHub Repository
- 브랜치: main (프로덕션), develop (개발)

**CI/CD 파이프라인**:
- GitHub Actions
- 자동 테스트 및 빌드
- 수동 배포 트리거

**배포 대상**:
- AWS EC2 Instance (단일 서버)
- Nginx (Web Server)
- systemd (프로세스 관리)

---

## 3. CI/CD 파이프라인

### 3.1 GitHub Actions 워크플로우

**파일 위치**: `.github/workflows/ci.yml`

**워크플로우 내용**:
```yaml
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    
    steps:
      - name: Checkout code
        uses: actions/checkout@v3
      
      # Backend Linting
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install Python dependencies
        run: |
          cd backend
          pip install -r requirements.txt
          pip install pylint pytest pytest-cov
      
      - name: Run Pylint
        run: |
          cd backend
          pylint app/ --fail-under=8.0
      
      # Backend Testing
      - name: Run Backend Tests
        run: |
          cd backend
          pytest tests/ --cov=app --cov-report=xml --cov-report=html
      
      - name: Upload Coverage Report
        uses: codecov/codecov-action@v3
        with:
          files: ./backend/coverage.xml
          flags: backend
      
      # Frontend Linting
      - name: Set up Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
      
      - name: Install Node dependencies
        run: |
          cd frontend
          npm ci
      
      - name: Run ESLint
        run: |
          cd frontend
          npm run lint
      
      # Frontend Testing
      - name: Run Frontend Tests
        run: |
          cd frontend
          npm test -- --coverage
      
      # Frontend Build
      - name: Build Frontend
        run: |
          cd frontend
          npm run build
      
      - name: Upload Build Artifacts
        uses: actions/upload-artifact@v3
        with:
          name: frontend-build
          path: frontend/dist/
```

**트리거 조건**:
- `main` 브랜치에 push
- `develop` 브랜치에 push
- Pull Request 생성

**실행 시간**: 약 5-10분

---

### 3.2 배포 승인 프로세스

**수동 배포**:
1. GitHub Actions에서 테스트 통과 확인
2. 개발자가 로컬에서 배포 스크립트 실행
3. 배포 완료 후 헬스 체크

**향후 자동 배포** (선택사항):
- GitHub Actions에서 자동 배포
- Approval 단계 추가
- Slack 알림

---

## 4. 배포 스크립트

### 4.1 전체 배포 스크립트

**파일 위치**: `scripts/deploy.sh`

**스크립트 내용**:
```bash
#!/bin/bash

set -e  # 에러 발생 시 즉시 종료

# 환경 변수
EC2_HOST="${EC2_HOST:-ec2-user@example.com}"
BACKEND_DIR="/opt/table-order-service/backend"
FRONTEND_DIR="/var/www/html"

echo "========================================="
echo "Table Order Service Deployment"
echo "========================================="

# 1. Backend 배포
echo ""
echo "[1/5] Deploying Backend..."
rsync -avz --exclude='.git' --exclude='venv' --exclude='__pycache__' \
  ./backend/ $EC2_HOST:$BACKEND_DIR/

echo "[2/5] Installing Backend Dependencies..."
ssh $EC2_HOST << 'EOF'
  cd /opt/table-order-service/backend
  source venv/bin/activate
  pip install -r requirements.txt
EOF

echo "[3/5] Running Database Migrations..."
ssh $EC2_HOST << 'EOF'
  cd /opt/table-order-service/backend
  source venv/bin/activate
  alembic upgrade head
EOF

# 2. Frontend 배포
echo ""
echo "[4/5] Building and Deploying Frontend..."
cd frontend
npm run build
rsync -avz --delete ./dist/ $EC2_HOST:$FRONTEND_DIR/
cd ..

# 3. 서비스 재시작
echo ""
echo "[5/5] Restarting Services..."
ssh $EC2_HOST << 'EOF'
  sudo systemctl restart table-order-backend
  sudo systemctl reload nginx
EOF

# 4. 헬스 체크
echo ""
echo "Waiting for services to start..."
sleep 5

echo "Checking Backend Health..."
ssh $EC2_HOST "curl -f http://localhost:8000/health || exit 1"

echo "Checking Frontend..."
ssh $EC2_HOST "curl -f http://localhost/ || exit 1"

echo ""
echo "========================================="
echo "Deployment Complete!"
echo "========================================="
```

**실행 방법**:
```bash
export EC2_HOST="ubuntu@ec2-xx-xx-xx-xx.ap-northeast-2.compute.amazonaws.com"
./scripts/deploy.sh
```

---

### 4.2 Backend 전용 배포

**파일 위치**: `scripts/deploy-backend.sh`

```bash
#!/bin/bash

set -e

EC2_HOST="${EC2_HOST:-ubuntu@example.com}"
BACKEND_DIR="/opt/table-order-service/backend"

echo "Deploying Backend Only..."

# 코드 복사
rsync -avz --exclude='.git' --exclude='venv' --exclude='__pycache__' \
  ./backend/ $EC2_HOST:$BACKEND_DIR/

# 의존성 설치
ssh $EC2_HOST << 'EOF'
  cd /opt/table-order-service/backend
  source venv/bin/activate
  pip install -r requirements.txt
EOF

# 마이그레이션
ssh $EC2_HOST << 'EOF'
  cd /opt/table-order-service/backend
  source venv/bin/activate
  alembic upgrade head
EOF

# 재시작
ssh $EC2_HOST "sudo systemctl restart table-order-backend"

echo "Backend Deployment Complete!"
```

---

### 4.3 Frontend 전용 배포

**파일 위치**: `scripts/deploy-frontend.sh`

```bash
#!/bin/bash

set -e

EC2_HOST="${EC2_HOST:-ubuntu@example.com}"
FRONTEND_DIR="/var/www/html"

echo "Deploying Frontend Only..."

# 빌드
cd frontend
npm run build

# 복사
rsync -avz --delete ./dist/ $EC2_HOST:$FRONTEND_DIR/

# Nginx 재로드
ssh $EC2_HOST "sudo systemctl reload nginx"

echo "Frontend Deployment Complete!"
```

---

## 5. 서버 초기 설정

### 5.1 EC2 인스턴스 초기 설정

**스크립트**: `scripts/setup-server.sh`

```bash
#!/bin/bash

set -e

echo "Setting up EC2 Instance..."

# 1. 시스템 업데이트
sudo apt update
sudo apt upgrade -y

# 2. 필수 패키지 설치
sudo apt install -y \
  nginx \
  python3.11 \
  python3.11-venv \
  python3-pip \
  postgresql-client \
  git \
  curl

# 3. Node.js 설치 (빌드용)
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# 4. 디렉터리 생성
sudo mkdir -p /opt/table-order-service/backend
sudo mkdir -p /var/www/html
sudo mkdir -p /var/log/table-order-service

# 5. 권한 설정
sudo chown -R ubuntu:ubuntu /opt/table-order-service
sudo chown -R ubuntu:ubuntu /var/www/html
sudo chown -R ubuntu:ubuntu /var/log/table-order-service

# 6. Python 가상 환경 생성
cd /opt/table-order-service/backend
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip

# 7. Nginx 설정
sudo cp /opt/table-order-service/nginx.conf /etc/nginx/sites-available/table-order
sudo ln -s /etc/nginx/sites-available/table-order /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl restart nginx

# 8. systemd 서비스 설정
sudo cp /opt/table-order-service/table-order-backend.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable table-order-backend

# 9. Let's Encrypt 설치
sudo apt install -y certbot python3-certbot-nginx

echo "Server Setup Complete!"
```

---

### 5.2 Nginx 설정 파일

**파일 위치**: `config/nginx.conf`

```nginx
server {
    listen 80;
    server_name example.com www.example.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name example.com www.example.com;

    # SSL 인증서 (Let's Encrypt)
    ssl_certificate /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    # 로그
    access_log /var/log/nginx/table-order-access.log;
    error_log /var/log/nginx/table-order-error.log;

    # Frontend (React)
    location / {
        root /var/www/html;
        try_files $uri $uri/ /index.html;
        
        # 캐싱
        location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
            expires 1y;
            add_header Cache-Control "public, immutable";
        }
    }

    # Backend API
    location /api/ {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # 타임아웃
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # SSE (Server-Sent Events)
    location /api/admin/orders/stream {
        proxy_pass http://localhost:8000;
        proxy_set_header Connection '';
        proxy_http_version 1.1;
        chunked_transfer_encoding off;
        proxy_buffering off;
        proxy_cache off;
        proxy_read_timeout 24h;
    }

    # 헬스 체크
    location /health {
        proxy_pass http://localhost:8000/health;
        access_log off;
    }
}
```

---

### 5.3 systemd 서비스 파일

**파일 위치**: `config/table-order-backend.service`

```ini
[Unit]
Description=Table Order Service Backend
After=network.target postgresql.service

[Service]
Type=simple
User=ubuntu
Group=ubuntu
WorkingDirectory=/opt/table-order-service/backend
Environment="PATH=/opt/table-order-service/backend/venv/bin"
Environment="PYTHONUNBUFFERED=1"

ExecStart=/opt/table-order-service/backend/venv/bin/uvicorn \
    main:app \
    --host 0.0.0.0 \
    --port 8000 \
    --workers 4 \
    --log-config logging.conf

Restart=always
RestartSec=10
StandardOutput=append:/var/log/table-order-service/backend.log
StandardError=append:/var/log/table-order-service/backend-error.log

[Install]
WantedBy=multi-user.target
```

---

## 6. 데이터베이스 마이그레이션

### 6.1 Alembic 설정

**초기 설정**:
```bash
cd backend
alembic init migrations
```

**설정 파일** (`alembic.ini`):
```ini
[alembic]
script_location = migrations
sqlalchemy.url = postgresql://user:pass@localhost/table_order_db

[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARN
handlers = console

[logger_sqlalchemy]
level = WARN
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S
```

---

### 6.2 마이그레이션 명령어

**마이그레이션 생성**:
```bash
alembic revision --autogenerate -m "Initial schema"
```

**마이그레이션 적용**:
```bash
alembic upgrade head
```

**마이그레이션 롤백**:
```bash
alembic downgrade -1
```

**마이그레이션 이력 확인**:
```bash
alembic history
```

---

## 7. 배포 체크리스트

### 7.1 배포 전 체크리스트

- [ ] 코드 리뷰 완료
- [ ] 로컬 테스트 통과
- [ ] GitHub Actions CI 통과
- [ ] 데이터베이스 백업 (프로덕션)
- [ ] 환경 변수 확인
- [ ] 마이그레이션 스크립트 검토

---

### 7.2 배포 중 체크리스트

- [ ] Backend 코드 배포
- [ ] Frontend 빌드 및 배포
- [ ] 의존성 설치
- [ ] 데이터베이스 마이그레이션
- [ ] 서비스 재시작
- [ ] 헬스 체크 통과

---

### 7.3 배포 후 체크리스트

- [ ] 웹사이트 접속 확인
- [ ] API 엔드포인트 테스트
- [ ] SSE 연결 테스트
- [ ] 로그 확인 (에러 없음)
- [ ] 모니터링 메트릭 확인
- [ ] 사용자 알림 (주요 배포 시)

---

## 8. 롤백 전략

### 8.1 롤백 절차

**코드 롤백**:
```bash
# 1. 이전 Git 태그로 체크아웃
git checkout v1.0.0

# 2. 재배포
./scripts/deploy.sh
```

**데이터베이스 롤백**:
```bash
# Alembic 다운그레이드
ssh $EC2_HOST << 'EOF'
  cd /opt/table-order-service/backend
  source venv/bin/activate
  alembic downgrade -1
EOF
```

---

### 8.2 긴급 롤백

**서비스 중단 시**:
```bash
# 1. 서비스 중지
ssh $EC2_HOST "sudo systemctl stop table-order-backend"

# 2. 이전 버전 복구
ssh $EC2_HOST "cp -r /opt/table-order-service/backend.backup /opt/table-order-service/backend"

# 3. 서비스 재시작
ssh $EC2_HOST "sudo systemctl start table-order-backend"
```

---

## 9. 모니터링 및 알림

### 9.1 배포 모니터링

**배포 성공 확인**:
- 헬스 체크 엔드포인트 (`/health`)
- 로그 파일 확인
- CloudWatch 메트릭 확인

**배포 실패 감지**:
- 서비스 시작 실패
- 헬스 체크 실패
- 에러 로그 증가

---

### 9.2 알림 설정 (향후)

**Slack 알림**:
- 배포 시작
- 배포 완료
- 배포 실패

**이메일 알림**:
- 배포 실패
- 롤백 실행

---

## 10. 무중단 배포 (향후)

### 10.1 Blue-Green 배포

**아키텍처**:
```
Load Balancer
    ↓
┌─────────┬─────────┐
│ Blue    │ Green   │
│ (현재)  │ (신규)  │
└─────────┴─────────┘
```

**배포 절차**:
1. Green 환경에 신규 버전 배포
2. Green 환경 테스트
3. 로드 밸런서 트래픽을 Green으로 전환
4. Blue 환경 종료 또는 대기

---

### 10.2 Rolling 배포

**아키텍처**:
```
Load Balancer
    ↓
┌─────────┬─────────┬─────────┐
│ Server1 │ Server2 │ Server3 │
└─────────┴─────────┴─────────┘
```

**배포 절차**:
1. Server1 배포 → 테스트
2. Server2 배포 → 테스트
3. Server3 배포 → 테스트

---

## 결론

Table Order Service의 배포 아키텍처가 정의되었습니다. 단순한 수동 배포 방식으로 시작하며, GitHub Actions를 통한 CI/CD 파이프라인을 구축했습니다.

**핵심 배포 전략**:
- CI/CD: GitHub Actions (자동 테스트 + 빌드)
- 배포: 수동 배포 (rsync + systemctl)
- 마이그레이션: Alembic
- 롤백: Git 태그 기반
- 모니터링: 헬스 체크 + 로그

**향후 개선사항**:
- 자동 배포 (GitHub Actions)
- 무중단 배포 (Blue-Green 또는 Rolling)
- 배포 알림 (Slack, Email)

**다음 단계**: Code Generation
