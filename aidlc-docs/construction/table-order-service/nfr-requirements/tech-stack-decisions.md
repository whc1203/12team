# Tech Stack Decisions - Table Order Service

## 개요

Table Order Service의 기술 스택 선택 및 근거를 정의합니다.

**선택 원칙**:
- 소규모 서비스에 적합한 단순한 스택
- 개발 생산성 우선
- 비용 효율성
- 향후 확장 가능성 고려

---

## 1. Backend 기술 스택

### 1.1 프레임워크: FastAPI

**선택**: FastAPI (Python)

**근거**:
1. **현대적 프레임워크**: 비동기 처리 (async/await) 지원
2. **자동 문서화**: OpenAPI/Swagger 자동 생성 (향후 필요 시)
3. **타입 힌팅**: Pydantic을 통한 데이터 검증
4. **성능**: 높은 성능 (Starlette 기반)
5. **개발 생산성**: 간결한 코드, 빠른 개발

**대안 비교**:
- Flask: 경량이지만 비동기 지원 부족
- Django: 풀스택이지만 과도한 기능 (ORM, Admin 등)
- Node.js: JavaScript 통일이지만 Python 생태계 선호

**버전**: FastAPI 0.100+ (최신 안정 버전)

---

### 1.2 ASGI 서버: Uvicorn

**선택**: Uvicorn

**근거**:
- FastAPI 공식 권장 ASGI 서버
- 높은 성능
- 간단한 설정

**프로덕션 설정**:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

**대안**: Hypercorn, Daphne (불필요)

---

### 1.3 ORM: SQLAlchemy

**선택**: SQLAlchemy 2.0+

**근거**:
- Python 표준 ORM
- 강력한 쿼리 빌더
- 비동기 지원 (SQLAlchemy 2.0+)
- PostgreSQL 완벽 지원

**사용 패턴**:
- Declarative Base 사용
- 비동기 세션 (AsyncSession)
- Alembic을 통한 마이그레이션

**대안**:
- Django ORM: Django 전용
- Tortoise ORM: 비동기 전용이지만 생태계 작음

---

### 1.4 인증: JWT (PyJWT)

**선택**: PyJWT

**근거**:
- 간단한 JWT 토큰 생성/검증
- 표준 라이브러리
- FastAPI와 통합 용이

**JWT 설정**:
- 알고리즘: HS256
- 만료 시간: 16시간
- 페이로드: user_id, user_type, store_id

**대안**:
- python-jose: 더 많은 기능이지만 불필요
- authlib: OAuth2 지원이지만 과도

---

### 1.5 비밀번호 해싱: bcrypt

**선택**: bcrypt (passlib)

**근거**:
- 업계 표준 해싱 알고리즘
- 솔트 자동 생성
- 조정 가능한 rounds (10 rounds)

**사용 예시**:
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
hashed = pwd_context.hash(password)
verified = pwd_context.verify(password, hashed)
```

**대안**:
- argon2: 더 안전하지만 복잡
- scrypt: 메모리 집약적

---

### 1.6 데이터 검증: Pydantic

**선택**: Pydantic (FastAPI 내장)

**근거**:
- FastAPI 기본 통합
- 타입 힌팅 기반 검증
- 자동 문서화
- 성능 우수

**사용 패턴**:
- Request/Response 모델 정의
- 데이터 검증 자동화

---

## 2. Frontend 기술 스택

### 2.1 프레임워크: React

**선택**: React 18+

**근거**:
1. **컴포넌트 기반**: 재사용 가능한 UI 컴포넌트
2. **생태계**: 풍부한 라이브러리 및 도구
3. **성능**: Virtual DOM, 효율적 렌더링
4. **커뮤니티**: 대규모 커뮤니티 및 문서
5. **개발 경험**: 빠른 개발, Hot Reload

**대안 비교**:
- Vue.js: 학습 곡선 낮지만 생태계 작음
- Angular: 풀스택이지만 복잡
- Svelte: 컴파일 기반이지만 생태계 작음

**버전**: React 18+ (최신 안정 버전)

---

### 2.2 빌드 도구: Vite

**선택**: Vite

**근거**:
- 빠른 개발 서버 (HMR)
- 빠른 빌드 (Rollup 기반)
- 간단한 설정
- React 공식 지원

**대안**:
- Create React App: 느린 빌드
- Webpack: 복잡한 설정

---

### 2.3 상태 관리: React Context API

**선택**: React Context API + useState/useReducer

**근거**:
- 단순한 상태 관리 (전역 상태 최소)
- 추가 라이브러리 불필요
- 학습 곡선 낮음

**상태 관리 범위**:
- 인증 상태 (JWT 토큰)
- 장바구니 (Browser Cookies)
- 언어 설정 (i18n)

**대안**:
- Redux: 과도한 보일러플레이트
- Zustand: 단순하지만 불필요
- Recoil: 복잡한 상태 관리 불필요

---

### 2.4 라우팅: React Router

**선택**: React Router v6

**근거**:
- React 표준 라우팅 라이브러리
- 선언적 라우팅
- 중첩 라우팅 지원

**라우팅 구조**:
```
/customer/menu
/customer/cart
/customer/orders
/admin/login
/admin/dashboard
/admin/tables
/admin/menus
```

---

### 2.5 HTTP 클라이언트: Axios

**선택**: Axios

**근거**:
- 간단한 API
- 인터셉터 지원 (JWT 토큰 자동 추가)
- 에러 처리 용이
- 브라우저 호환성

**설정 예시**:
```javascript
axios.interceptors.request.use(config => {
  const token = Cookies.get('auth_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
```

**대안**:
- Fetch API: 기본 API이지만 기능 부족
- SWR/React Query: 캐싱 기능이지만 불필요

---

### 2.6 UI 라이브러리: Tailwind CSS

**선택**: Tailwind CSS

**근거**:
- 유틸리티 우선 CSS
- 빠른 개발
- 일관된 디자인
- 작은 번들 크기 (PurgeCSS)

**대안**:
- Material-UI: 무겁고 커스터마이징 어려움
- Bootstrap: 전통적이지만 유연성 부족
- Styled Components: CSS-in-JS이지만 성능 이슈

---

### 2.7 다국어: react-i18next

**선택**: react-i18next

**근거**:
- React 표준 i18n 라이브러리
- 간단한 API
- 동적 언어 전환

**지원 언어**: 한국어(ko), 영어(en)

---

## 3. 데이터베이스

### 3.1 RDBMS: PostgreSQL

**선택**: PostgreSQL 14+

**근거**:
1. **고급 기능**: JSON 타입, 전문 검색, 트랜잭션
2. **성능**: 우수한 쿼리 성능
3. **안정성**: 검증된 안정성
4. **오픈소스**: 무료, 활발한 커뮤니티
5. **AWS RDS 지원**: 관리형 서비스 사용 가능

**대안 비교**:
- MySQL: 널리 사용되지만 고급 기능 부족
- SQLite: 경량이지만 프로덕션 부적합
- MongoDB: NoSQL이지만 관계형 데이터 부적합

**버전**: PostgreSQL 14+ (최신 안정 버전)

---

### 3.2 데이터베이스 마이그레이션: Alembic

**선택**: Alembic

**근거**:
- SQLAlchemy 공식 마이그레이션 도구
- 버전 관리
- 자동 마이그레이션 생성

**사용 패턴**:
```bash
alembic init migrations
alembic revision --autogenerate -m "Initial schema"
alembic upgrade head
```

---

## 4. 클라우드 및 인프라

### 4.1 클라우드 플랫폼: AWS

**선택**: Amazon Web Services (AWS)

**근거**:
1. **시장 점유율**: 가장 널리 사용
2. **서비스 다양성**: EC2, RDS, S3 등
3. **무료 티어**: 초기 비용 절감
4. **문서화**: 풍부한 문서 및 튜토리얼
5. **확장성**: 향후 확장 용이

**대안 비교**:
- Azure: Microsoft 생태계 중심
- GCP: Google 생태계 중심
- On-Premise: 초기 비용 높음

---

### 4.2 컴퓨팅: AWS EC2

**선택**: AWS EC2 t3.small

**사양**:
- vCPU: 2
- 메모리: 2GB
- 네트워크: 최대 5Gbps
- 스토리지: 20GB EBS

**근거**:
- 동시 사용자 50명 처리 가능
- 비용 효율적 ($20-40/월)
- 버스트 가능 (t3 시리즈)

**대안**:
- t3.micro: 메모리 부족 (1GB)
- t3.medium: 과도한 사양 (4GB)

---

### 4.3 데이터베이스: AWS RDS PostgreSQL

**선택**: AWS RDS PostgreSQL t3.micro

**사양**:
- vCPU: 2
- 메모리: 1GB
- 스토리지: 20GB SSD
- 백업: 자동 백업 (선택사항)

**근거**:
- 관리형 서비스 (자동 패치, 백업)
- 비용 효율적 ($15-25/월)
- PostgreSQL 완벽 지원

**대안**:
- EC2에 직접 설치: 관리 부담
- Aurora: 과도한 비용

---

### 4.4 스토리지: AWS S3

**선택**: AWS S3 Standard

**사용 용도**:
- 메뉴 이미지 저장
- 정적 파일 (Frontend 빌드 결과)

**근거**:
- 저렴한 비용 ($5-10/월)
- 높은 가용성 (99.99%)
- CDN 통합 (CloudFront, 선택사항)

**대안**:
- EBS: 블록 스토리지 (이미지 부적합)
- EFS: 파일 시스템 (과도한 비용)

---

### 4.5 배포 방식: 전통적 배포

**선택**: 전통적 배포 (SSH + rsync)

**배포 절차**:
1. Frontend 빌드 (`npm run build`)
2. Backend 코드 복사 (rsync)
3. Frontend 빌드 결과 복사 (S3 또는 EC2)
4. 서비스 재시작 (`systemctl restart app`)

**근거**:
- 단순한 배포 프로세스
- Docker 불필요 (복잡도 증가)
- 비용 절감

**대안**:
- Docker: 컨테이너화 불필요
- Kubernetes: 오케스트레이션 불필요

---

## 5. CI/CD 및 개발 도구

### 5.1 CI/CD: GitHub Actions

**선택**: GitHub Actions

**파이프라인**:
1. 코드 푸시 시 자동 실행
2. Linting (Pylint, ESLint)
3. Unit Test (pytest, Jest)
4. Integration Test
5. 빌드 (Frontend)
6. 수동 배포 트리거

**근거**:
- GitHub 통합
- 무료 (월 2,000분)
- 간단한 설정 (YAML)

**대안**:
- GitLab CI: GitLab 사용 시
- Jenkins: 복잡한 설정
- CircleCI: 유료

---

### 5.2 버전 관리: Git + GitHub

**선택**: Git + GitHub

**브랜치 전략**: GitHub Flow
- `main`: 프로덕션 브랜치
- `feature/*`: 기능 브랜치
- Pull Request 기반 병합

**근거**:
- 업계 표준
- 간단한 워크플로우
- GitHub Actions 통합

---

### 5.3 코드 품질: Linter

**Backend**: Pylint
```bash
pylint backend/
```

**Frontend**: ESLint
```bash
eslint src/
```

**근거**:
- 코드 품질 유지
- 일관된 코드 스타일
- 자동화 가능 (CI/CD)

---

### 5.4 테스트 프레임워크

**Backend**: pytest
```bash
pytest tests/ --cov=backend --cov-report=html
```

**Frontend**: Jest + React Testing Library
```bash
npm test -- --coverage
```

**근거**:
- 업계 표준
- 풍부한 플러그인
- 커버리지 측정 용이

---

## 6. 모니터링 및 로깅

### 6.1 로깅: Python logging

**선택**: Python logging (표준 라이브러리)

**로그 레벨**:
- DEBUG: 개발 환경
- INFO: 일반 정보
- WARNING: 경고
- ERROR: 에러
- CRITICAL: 치명적 에러

**로그 포맷**:
```python
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

**근거**:
- 표준 라이브러리 (추가 설치 불필요)
- 간단한 설정
- 파일 로테이션 지원

---

### 6.2 모니터링: AWS CloudWatch

**선택**: AWS CloudWatch

**모니터링 항목**:
- EC2 메트릭: CPU, 메모리, 디스크
- RDS 메트릭: 연결 수, 쿼리 성능
- 로그 수집 (선택사항)

**근거**:
- AWS 기본 통합
- 무료 티어 (기본 메트릭)
- 간단한 설정

**대안**:
- Prometheus + Grafana: 복잡한 설정
- Datadog: 유료

---

### 6.3 에러 추적: 로그 파일

**선택**: 로그 파일 직접 확인

**에러 로깅**:
```python
try:
    # 비즈니스 로직
except Exception as e:
    logger.error(f"Error: {str(e)}", exc_info=True)
```

**근거**:
- 별도 도구 불필요
- 비용 절감
- 소규모 서비스로 충분

**대안**:
- Sentry: 유료 (무료 티어 제한적)
- Rollbar: 유료

---

## 7. 개발 환경

### 7.1 개발 도구

**IDE**: VS Code (권장)
- Python 확장
- ESLint 확장
- Prettier 확장 (선택사항)

**패키지 관리**:
- Backend: pip + requirements.txt
- Frontend: npm + package.json

---

### 7.2 로컬 개발 환경

**Backend**:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

**Frontend**:
```bash
npm install
npm run dev
```

**데이터베이스**: PostgreSQL (로컬 설치 또는 Docker)

---

## 8. 보안 도구

### 8.1 HTTPS: Let's Encrypt

**선택**: Let's Encrypt (무료 SSL 인증서)

**설정**: Nginx + Certbot
```bash
certbot --nginx -d example.com
```

**근거**:
- 무료
- 자동 갱신
- 업계 표준

---

### 8.2 방화벽: AWS Security Group

**선택**: AWS Security Group

**규칙**:
- 인바운드: 80 (HTTP), 443 (HTTPS), 22 (SSH)
- 아웃바운드: 모두 허용

**근거**:
- AWS 기본 기능
- 간단한 설정
- 무료

---

## 9. 기술 스택 요약

### 9.1 Backend

| 항목 | 선택 | 버전 |
|------|------|------|
| 프레임워크 | FastAPI | 0.100+ |
| ASGI 서버 | Uvicorn | 최신 |
| ORM | SQLAlchemy | 2.0+ |
| 인증 | PyJWT | 최신 |
| 비밀번호 | bcrypt (passlib) | 최신 |
| 데이터 검증 | Pydantic | FastAPI 내장 |

---

### 9.2 Frontend

| 항목 | 선택 | 버전 |
|------|------|------|
| 프레임워크 | React | 18+ |
| 빌드 도구 | Vite | 최신 |
| 상태 관리 | Context API | React 내장 |
| 라우팅 | React Router | v6 |
| HTTP 클라이언트 | Axios | 최신 |
| UI 라이브러리 | Tailwind CSS | 최신 |
| 다국어 | react-i18next | 최신 |

---

### 9.3 데이터베이스 및 인프라

| 항목 | 선택 | 사양 |
|------|------|------|
| 데이터베이스 | PostgreSQL | 14+ |
| 마이그레이션 | Alembic | 최신 |
| 클라우드 | AWS | - |
| 컴퓨팅 | EC2 t3.small | 2 vCPU, 2GB RAM |
| DB 호스팅 | RDS t3.micro | 2 vCPU, 1GB RAM |
| 스토리지 | S3 Standard | - |

---

### 9.4 개발 도구

| 항목 | 선택 |
|------|------|
| CI/CD | GitHub Actions |
| 버전 관리 | Git + GitHub |
| Linter | Pylint, ESLint |
| 테스트 | pytest, Jest |
| 모니터링 | AWS CloudWatch |
| 로깅 | Python logging |

---

## 10. 기술 스택 의존성

### 10.1 Backend 의존성 (requirements.txt)

```txt
fastapi==0.100.0
uvicorn[standard]==0.23.0
sqlalchemy==2.0.20
alembic==1.11.0
psycopg2-binary==2.9.7
pydantic==2.0.0
pyjwt==2.8.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
```

---

### 10.2 Frontend 의존성 (package.json)

```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.14.0",
    "axios": "^1.4.0",
    "react-i18next": "^13.0.0",
    "i18next": "^23.0.0",
    "js-cookie": "^3.0.5"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.0.0",
    "vite": "^4.4.0",
    "tailwindcss": "^3.3.0",
    "eslint": "^8.45.0",
    "jest": "^29.6.0",
    "@testing-library/react": "^14.0.0"
  }
}
```

---

## 11. 기술 스택 검증

### 11.1 호환성 검증

**Backend**:
- FastAPI + SQLAlchemy: ✅ 완벽 호환
- FastAPI + PostgreSQL: ✅ 완벽 호환
- FastAPI + JWT: ✅ 완벽 호환

**Frontend**:
- React + Vite: ✅ 완벽 호환
- React + Tailwind CSS: ✅ 완벽 호환
- React + Axios: ✅ 완벽 호환

**인프라**:
- AWS EC2 + RDS: ✅ 완벽 호환
- AWS S3 + CloudFront: ✅ 완벽 호환 (선택사항)

---

### 11.2 성능 검증

**예상 성능**:
- API 응답 시간: 200-500ms (목표: 1초 이내) ✅
- 동시 요청 처리: 50개 (목표: 50개) ✅
- SSE 지연: 2-3초 (목표: 5초 이내) ✅

---

### 11.3 비용 검증

**예상 월간 비용**: $50-100 ✅
- EC2 t3.small: $20-40
- RDS t3.micro: $15-25
- S3: $5-10
- 기타: $10-25

---

## 결론

Table Order Service의 기술 스택이 결정되었습니다. 소규모 서비스에 적합한 단순하고 비용 효율적인 스택으로, 개발 생산성과 향후 확장 가능성을 모두 고려했습니다.

**핵심 기술 스택**:
- Backend: FastAPI + PostgreSQL + AWS
- Frontend: React + Vite + Tailwind CSS
- 인프라: AWS EC2 + RDS + S3
- CI/CD: GitHub Actions

**다음 단계**: NFR Design (nfr-design.md)
