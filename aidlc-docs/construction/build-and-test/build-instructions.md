# Build Instructions - Table Order Service

## Prerequisites

### System Requirements
- **OS**: Ubuntu 22.04 LTS (또는 Windows 10/11, macOS)
- **Memory**: 최소 4GB RAM
- **Disk Space**: 최소 2GB 여유 공간

### Required Software
- **Python**: 3.11+
- **Node.js**: 18+
- **PostgreSQL**: 14+
- **Git**: 최신 버전

### Build Tools
- **Backend**: pip, venv
- **Frontend**: npm, Vite

---

## Environment Setup

### 1. Clone Repository
```bash
git clone <repository-url>
cd table-order-service
```

### 2. Configure Environment Variables
```bash
cp .env.example .env
```

`.env` 파일을 수정하여 다음 값들을 설정:
- `DATABASE_URL`: PostgreSQL 연결 문자열
- `JWT_SECRET`: JWT 시크릿 키 (프로덕션에서는 안전한 값 사용)
- `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`: AWS 자격 증명
- `AWS_S3_BUCKET`: S3 버킷 이름

---

## Backend Build

### 1. Create Virtual Environment
```bash
cd backend
python -m venv venv
```

### 2. Activate Virtual Environment
```bash
# Linux/macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Expected Output**:
```
Successfully installed fastapi-0.100.0 uvicorn-0.23.0 sqlalchemy-2.0.20 ...
```

### 4. Setup Database
```bash
# Create database
createdb table_order_db

# Run migrations
alembic upgrade head
```

**Expected Output**:
```
INFO  [alembic.runtime.migration] Running upgrade  -> 001, Initial schema
```

### 5. Verify Backend Build
```bash
# Check imports
python -c "from app.main import app; print('Backend build successful')"
```

**Expected Output**:
```
Backend build successful
```

---

## Frontend Build

### 1. Install Dependencies
```bash
cd frontend
npm install
```

**Expected Output**:
```
added 1234 packages in 30s
```

### 2. Build for Production
```bash
npm run build
```

**Expected Output**:
```
vite v4.4.0 building for production...
✓ 1234 modules transformed.
dist/index.html                  0.45 kB
dist/assets/index-abc123.js    123.45 kB │ gzip: 45.67 kB
✓ built in 5.67s
```

**Build Artifacts**:
- `frontend/dist/` - 프로덕션 빌드 결과
- `frontend/dist/index.html` - 메인 HTML
- `frontend/dist/assets/` - JS, CSS 파일

### 3. Verify Frontend Build
```bash
# Check build artifacts
ls -la dist/
```

**Expected Files**:
- `index.html`
- `assets/index-*.js`
- `assets/index-*.css`

---

## Development Build

### Backend Development Server
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Frontend Development Server
```bash
cd frontend
npm run dev
```

**Expected Output**:
```
VITE v4.4.0  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
  ➜  press h to show help
```

---

## Troubleshooting

### Build Fails with Python Version Error
**Cause**: Python 버전이 3.11 미만

**Solution**:
```bash
python --version  # 버전 확인
# Python 3.11+ 설치 필요
```

### Build Fails with Dependency Errors (Backend)
**Cause**: pip 버전이 오래되었거나 의존성 충돌

**Solution**:
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Build Fails with Node Modules Error (Frontend)
**Cause**: node_modules 손상 또는 버전 불일치

**Solution**:
```bash
rm -rf node_modules package-lock.json
npm install
```

### Database Migration Fails
**Cause**: 데이터베이스가 생성되지 않았거나 연결 실패

**Solution**:
```bash
# PostgreSQL 서비스 확인
sudo systemctl status postgresql

# 데이터베이스 생성
createdb table_order_db

# 연결 문자열 확인
echo $DATABASE_URL
```

### Frontend Build Fails with Memory Error
**Cause**: Node.js 메모리 부족

**Solution**:
```bash
export NODE_OPTIONS="--max-old-space-size=4096"
npm run build
```

---

## Build Verification Checklist

### Backend
- [ ] Virtual environment created
- [ ] Dependencies installed (no errors)
- [ ] Database migrations applied
- [ ] Backend imports successfully
- [ ] Development server starts without errors

### Frontend
- [ ] Dependencies installed (no errors)
- [ ] Production build completes successfully
- [ ] Build artifacts generated in `dist/`
- [ ] Development server starts without errors

---

## Next Steps

After successful build:
1. Run unit tests (see `unit-test-instructions.md`)
2. Run integration tests (see `integration-test-instructions.md`)
3. Run performance tests (see `performance-test-instructions.md`)

---

## Build Time Estimates

- **Backend Build**: 2-5 minutes
- **Frontend Build**: 3-7 minutes
- **Total Build Time**: 5-12 minutes

---

## Common Warnings (Acceptable)

### Backend
- `DeprecationWarning`: 일부 라이브러리의 deprecation 경고는 무시 가능
- `UserWarning`: Pydantic 관련 경고는 무시 가능

### Frontend
- `(!) Some chunks are larger than 500 KiB`: 프로덕션 빌드에서 정상
- `Use of eval is strongly discouraged`: 개발 모드에서만 발생

---

## Build Artifacts Summary

### Backend
- **Location**: `backend/`
- **Artifacts**: Python bytecode (`__pycache__/`), Virtual environment (`venv/`)

### Frontend
- **Location**: `frontend/dist/`
- **Artifacts**: 
  - `index.html` (0.45 kB)
  - `assets/index-*.js` (~120 kB gzipped)
  - `assets/index-*.css` (~10 kB gzipped)

---

## Deployment Build

프로덕션 배포를 위한 빌드는 `deployment-architecture.md`를 참조하세요.
