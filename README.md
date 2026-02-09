# Table Order Service

소규모 매장을 위한 테이블 주문 서비스입니다.

## 기능

### 고객 기능
- 테이블 자동 로그인
- 메뉴 조회 및 탐색
- 장바구니 관리
- 주문 생성 및 내역 조회

### 관리자 기능
- 실시간 주문 모니터링 (SSE)
- 주문 상태 관리
- 테이블 관리
- 메뉴 관리 (CRUD)

## 기술 스택

### Backend
- FastAPI 0.100+
- SQLAlchemy 2.0+
- PostgreSQL 14+
- JWT Authentication
- AWS S3 (이미지 저장)

### Frontend
- React 18+
- Vite
- Tailwind CSS
- Axios
- React Router v6

## 설치 및 실행

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+

### Backend 설정

```bash
cd backend

# 가상 환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# 환경 변수 설정
cp ../.env.example .env
# .env 파일 수정

# 데이터베이스 마이그레이션
alembic upgrade head

# 서버 실행
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend 설정

```bash
cd frontend

# 의존성 설치
npm install

# 개발 서버 실행
npm run dev

# 프로덕션 빌드
npm run build
```

## 테스트

### Backend 테스트
```bash
cd backend
pytest tests/ --cov=app --cov-report=html
```

### Frontend 테스트
```bash
cd frontend
npm test -- --coverage
```

## 배포

배포 가이드는 `aidlc-docs/construction/table-order-service/infrastructure-design/deployment-architecture.md`를 참조하세요.

## API 문서

Backend 서버 실행 후 다음 URL에서 API 문서를 확인할 수 있습니다:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 라이선스

MIT License
