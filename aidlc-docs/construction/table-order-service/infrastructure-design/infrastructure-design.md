# Infrastructure Design - Table Order Service

## 개요

Table Order Service의 인프라 설계를 정의합니다. 논리적 컴포넌트를 실제 AWS 서비스에 매핑하고 배포 환경을 구성합니다.

**설계 원칙**:
- 소규모 서비스에 적합한 단순한 인프라
- AWS 관리형 서비스 활용
- 비용 효율성
- 향후 확장 가능성 고려

---

## 1. 인프라 개요

### 1.1 클라우드 제공자

**선택**: Amazon Web Services (AWS)

**근거**:
- 시장 점유율 1위
- 풍부한 관리형 서비스
- 무료 티어 제공
- 확장성 및 안정성

**리전**: ap-northeast-2 (서울)

---

### 1.2 환경 구성

**환경**:
- Development (개발)
- Production (프로덕션)

**환경별 차이**:
| 항목 | Development | Production |
|------|-------------|------------|
| EC2 인스턴스 | t3.micro | t3.small |
| RDS 인스턴스 | t3.micro | t3.micro |
| 도메인 | localhost | example.com |
| HTTPS | 선택사항 | 필수 |
| 백업 | 없음 | 선택사항 |

---

## 2. 컴퓨팅 인프라

### 2.1 애플리케이션 서버 (AWS EC2)

**서비스**: Amazon EC2

**인스턴스 타입**: t3.small

**사양**:
- vCPU: 2
- 메모리: 2GB RAM
- 네트워크: 최대 5 Gbps
- 스토리지: 20GB EBS (gp3)

**운영 체제**: Ubuntu 22.04 LTS

**설치 소프트웨어**:
- Nginx 1.18+
- Python 3.11+
- Node.js 18+ (빌드용)
- Git
- Certbot (Let's Encrypt)

**보안 그룹** (table-order-ec2-sg):
```
인바운드 규칙:
- SSH (22): 관리자 IP만 (예: 203.0.113.0/32)
- HTTP (80): 0.0.0.0/0 (모든 IP)
- HTTPS (443): 0.0.0.0/0 (모든 IP)

아웃바운드 규칙:
- 모든 트래픽: 0.0.0.0/0
```

**Elastic IP**: 고정 IP 할당 (선택사항)

**예상 비용**: $20-40/월

---

### 2.2 프로세스 관리 (systemd)

**Backend 서비스** (`/etc/systemd/system/table-order-backend.service`):
```ini
[Unit]
Description=Table Order Service Backend
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/opt/table-order-service/backend
Environment="PATH=/opt/table-order-service/backend/venv/bin"
ExecStart=/opt/table-order-service/backend/venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**명령어**:
```bash
sudo systemctl start table-order-backend
sudo systemctl enable table-order-backend
sudo systemctl status table-order-backend
```

---

## 3. 데이터베이스 인프라

### 3.1 관계형 데이터베이스 (AWS RDS)

**서비스**: Amazon RDS for PostgreSQL

**인스턴스 타입**: db.t3.micro

**사양**:
- vCPU: 2
- 메모리: 1GB RAM
- 스토리지: 20GB SSD (gp3)
- 엔진: PostgreSQL 14.x

**데이터베이스 이름**: `table_order_db`

**보안 그룹** (table-order-rds-sg):
```
인바운드 규칙:
- PostgreSQL (5432): EC2 보안 그룹만 (table-order-ec2-sg)

아웃바운드 규칙:
- 모든 트래픽: 0.0.0.0/0
```

**파라미터 그룹**:
- `max_connections`: 100
- `shared_buffers`: 256MB
- `effective_cache_size`: 768MB

**백업 설정**:
- 자동 백업: 비활성화 (초기 단계)
- 백업 보관 기간: 0일
- 향후: 7일 보관 활성화

**Multi-AZ**: 비활성화 (단일 AZ)

**예상 비용**: $15-25/월

---

### 3.2 데이터베이스 연결

**연결 문자열**:
```
postgresql://username:password@rds-endpoint.ap-northeast-2.rds.amazonaws.com:5432/table_order_db
```

**연결 풀 설정** (SQLAlchemy):
```python
engine = create_engine(
    DATABASE_URL,
    pool_size=5,
    max_overflow=15,
    pool_timeout=30,
    pool_recycle=3600
)
```

---

## 4. 스토리지 인프라

### 4.1 객체 스토리지 (AWS S3)

**서비스**: Amazon S3

**버킷 이름**: `table-order-service-images`

**리전**: ap-northeast-2 (서울)

**스토리지 클래스**: S3 Standard

**버킷 정책** (Public Read):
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
    "AllowedMethods": ["GET", "PUT", "POST", "DELETE"],
    "AllowedOrigins": [
      "https://example.com",
      "http://localhost:3000"
    ],
    "ExposeHeaders": ["ETag"]
  }
]
```

**폴더 구조**:
```
table-order-service-images/
├── menus/
│   └── {store_id}/
│       └── {menu_id}.jpg
└── default/
    └── default-menu.png
```

**예상 비용**: $5-10/월

---

### 4.2 블록 스토리지 (AWS EBS)

**서비스**: Amazon EBS

**볼륨 타입**: gp3 (General Purpose SSD)

**용량**: 20GB

**용도**: EC2 루트 볼륨

**IOPS**: 3,000 (기본값)

**처리량**: 125 MB/s (기본값)

---

## 5. 네트워킹 인프라

### 5.1 Virtual Private Cloud (VPC)

**서비스**: Amazon VPC

**CIDR 블록**: 10.0.0.0/16

**서브넷**:
- Public Subnet: 10.0.1.0/24 (EC2)
- Private Subnet: 10.0.2.0/24 (RDS)

**인터넷 게이트웨이**: 연결됨 (Public Subnet)

**라우팅 테이블**:
```
Public Subnet:
- 10.0.0.0/16 → local
- 0.0.0.0/0 → Internet Gateway

Private Subnet:
- 10.0.0.0/16 → local
```

---

### 5.2 도메인 및 DNS

**도메인 등록**: 외부 도메인 등록 서비스 (예: Gabia, AWS Route 53)

**DNS 설정**:
```
A 레코드:
- example.com → EC2 Elastic IP

CNAME 레코드 (선택사항):
- www.example.com → example.com
```

---

### 5.3 SSL/TLS 인증서

**서비스**: Let's Encrypt (무료)

**도구**: Certbot

**설치**:
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d example.com -d www.example.com
```

**자동 갱신**:
```bash
# Cron Job
0 0 * * * certbot renew --quiet
```

**인증서 위치**:
- 인증서: `/etc/letsencrypt/live/example.com/fullchain.pem`
- 개인 키: `/etc/letsencrypt/live/example.com/privkey.pem`

---

## 6. 보안 인프라

### 6.1 IAM (Identity and Access Management)

**IAM 사용자**: `table-order-service-user`

**권한 정책**:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:GetObject",
        "s3:DeleteObject"
      ],
      "Resource": "arn:aws:s3:::table-order-service-images/*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "secretsmanager:GetSecretValue"
      ],
      "Resource": "arn:aws:secretsmanager:ap-northeast-2:*:secret:table-order-service/*"
    }
  ]
}
```

**액세스 키**: 프로덕션 환경에서 사용

---

### 6.2 Secrets Manager

**서비스**: AWS Secrets Manager

**시크릿 이름**: `table-order-service/prod`

**시크릿 내용**:
```json
{
  "DATABASE_URL": "postgresql://username:password@rds-endpoint:5432/table_order_db",
  "JWT_SECRET": "your-secret-key-here",
  "AWS_ACCESS_KEY_ID": "AKIAIOSFODNN7EXAMPLE",
  "AWS_SECRET_ACCESS_KEY": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
}
```

**액세스**:
```python
import boto3
import json

def get_secret():
    client = boto3.client('secretsmanager', region_name='ap-northeast-2')
    response = client.get_secret_value(SecretId='table-order-service/prod')
    return json.loads(response['SecretString'])
```

**예상 비용**: $0.40/월 (시크릿 1개)

---

## 7. 모니터링 인프라

### 7.1 CloudWatch

**서비스**: Amazon CloudWatch

**메트릭 수집**:
- EC2: CPU, 메모리, 디스크, 네트워크
- RDS: 연결 수, CPU, 메모리, 스토리지, 쿼리 성능

**알람** (선택사항):
- EC2 CPU > 80% (5분 연속)
- RDS 연결 수 > 80
- RDS 스토리지 < 2GB

**로그 그룹** (선택사항):
- `/aws/ec2/table-order-service`
- `/aws/rds/table-order-service`

**예상 비용**: $5-10/월 (기본 메트릭 무료)

---

### 7.2 로그 관리

**로그 위치** (EC2):
- Backend: `/var/log/table-order-service/backend.log`
- Nginx 액세스: `/var/log/nginx/access.log`
- Nginx 에러: `/var/log/nginx/error.log`

**로그 로테이션** (`/etc/logrotate.d/table-order-service`):
```
/var/log/table-order-service/*.log {
    daily
    rotate 7
    compress
    delaycompress
    missingok
    notifempty
    create 0640 ubuntu ubuntu
}
```

---

## 8. 배포 인프라

### 8.1 CI/CD (GitHub Actions)

**서비스**: GitHub Actions

**워크플로우 파일** (`.github/workflows/ci.yml`):
```yaml
name: CI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      
      - name: Run linter
        run: |
          cd backend
          pylint **/*.py
      
      - name: Run tests
        run: |
          cd backend
          pytest tests/ --cov=. --cov-report=html
      
      - name: Build frontend
        run: |
          cd frontend
          npm install
          npm run build
```

**예상 비용**: 무료 (월 2,000분)

---

### 8.2 배포 스크립트

**위치**: `scripts/deploy.sh`

**내용**:
```bash
#!/bin/bash

set -e

echo "Deploying Table Order Service..."

# Backend 배포
echo "Deploying backend..."
rsync -avz --exclude='.git' --exclude='venv' \
  ./backend/ ubuntu@$EC2_HOST:/opt/table-order-service/backend/

ssh ubuntu@$EC2_HOST << 'EOF'
  cd /opt/table-order-service/backend
  source venv/bin/activate
  pip install -r requirements.txt
  alembic upgrade head
  sudo systemctl restart table-order-backend
EOF

# Frontend 배포
echo "Deploying frontend..."
cd frontend
npm run build
rsync -avz --delete ./dist/ ubuntu@$EC2_HOST:/var/www/html/

ssh ubuntu@$EC2_HOST "sudo systemctl reload nginx"

echo "Deployment complete!"
```

---

## 9. 비용 추정

### 9.1 월간 비용

| 서비스 | 사양 | 예상 비용 |
|--------|------|-----------|
| EC2 t3.small | 2 vCPU, 2GB RAM | $20-40 |
| RDS t3.micro | 2 vCPU, 1GB RAM | $15-25 |
| EBS gp3 | 20GB | $2 |
| S3 Standard | 10GB, 1,000 요청 | $5-10 |
| Secrets Manager | 1개 시크릿 | $0.40 |
| CloudWatch | 기본 메트릭 | $5-10 |
| 데이터 전송 | 10GB/월 | $1-2 |
| **총계** | | **$48-89/월** |

**참고**: 
- AWS 무료 티어 적용 시 첫 12개월 비용 절감 가능
- 실제 비용은 사용량에 따라 변동

---

### 9.2 비용 최적화

**최적화 방안**:
1. Reserved Instances (1년 약정): 30-40% 절감
2. Savings Plans: 유연한 할인
3. S3 Lifecycle 정책: 오래된 이미지 Glacier로 이동
4. CloudWatch 로그 보관 기간 단축

---

## 10. 재해 복구 및 백업

### 10.1 백업 전략

**RDS 백업** (향후 활성화):
- 자동 백업: 일일 (오전 3시)
- 백업 보관 기간: 7일
- 스냅샷: 수동 생성 (주요 배포 전)

**S3 버전 관리** (선택사항):
- 이미지 삭제 시 복구 가능
- 30일 후 영구 삭제

**애플리케이션 코드**:
- Git 저장소 (GitHub)
- 태그 기반 버전 관리

---

### 10.2 재해 복구 계획

**RTO (Recovery Time Objective)**: 4-8시간

**RPO (Recovery Point Objective)**: 24시간

**복구 절차**:
1. 새로운 EC2 인스턴스 생성
2. 최신 코드 배포
3. RDS 스냅샷에서 복구 (백업 활성화 시)
4. DNS 업데이트 (Elastic IP 재할당)

---

## 11. 확장 계획

### 11.1 수직 확장 (Scale Up)

**EC2 인스턴스 업그레이드**:
- t3.small → t3.medium (4GB RAM)
- t3.medium → t3.large (8GB RAM)

**RDS 인스턴스 업그레이드**:
- t3.micro → t3.small (2GB RAM)
- t3.small → t3.medium (4GB RAM)

---

### 11.2 수평 확장 (Scale Out)

**로드 밸런서 추가**:
```
Internet
    ↓
Application Load Balancer (ALB)
    ↓
┌─────────┬─────────┬─────────┐
│ EC2 #1  │ EC2 #2  │ EC2 #3  │
└─────────┴─────────┴─────────┘
    ↓
RDS (Read Replica 추가)
```

**Auto Scaling Group**:
- 최소 인스턴스: 2
- 최대 인스턴스: 5
- 스케일링 정책: CPU > 70%

---

## 12. 인프라 다이어그램

### 12.1 네트워크 다이어그램

```
┌─────────────────────────────────────────────────────────────┐
│                        Internet                              │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTPS (443)
                         ↓
┌─────────────────────────────────────────────────────────────┐
│                     AWS VPC (10.0.0.0/16)                    │
│                                                               │
│  ┌────────────────────────────────────────────────────────┐ │
│  │         Public Subnet (10.0.1.0/24)                    │ │
│  │                                                         │ │
│  │  ┌──────────────────────────────────────────────────┐  │ │
│  │  │  EC2 Instance (t3.small)                         │  │ │
│  │  │  - Nginx (Web Server)                            │  │ │
│  │  │  - FastAPI Backend                               │  │ │
│  │  │  - React Frontend (Static)                       │  │ │
│  │  │  Security Group: table-order-ec2-sg              │  │ │
│  │  └──────────────────────────────────────────────────┘  │ │
│  │                                                         │ │
│  └────────────────────────────────────────────────────────┘ │
│                         │                                    │
│                         │ PostgreSQL (5432)                  │
│                         ↓                                    │
│  ┌────────────────────────────────────────────────────────┐ │
│  │         Private Subnet (10.0.2.0/24)                   │ │
│  │                                                         │ │
│  │  ┌──────────────────────────────────────────────────┐  │ │
│  │  │  RDS PostgreSQL (t3.micro)                       │  │ │
│  │  │  - Database: table_order_db                      │  │ │
│  │  │  Security Group: table-order-rds-sg              │  │ │
│  │  └──────────────────────────────────────────────────┘  │ │
│  │                                                         │ │
│  └────────────────────────────────────────────────────────┘ │
│                                                               │
└───────────────────────────────────────────────────────────────┘

                         │
                         │ S3 API (HTTPS)
                         ↓
┌─────────────────────────────────────────────────────────────┐
│                      AWS S3 Bucket                           │
│              table-order-service-images                      │
│  - Menu Images                                               │
│  - Public Read Access                                        │
└─────────────────────────────────────────────────────────────┘
```

---

## 결론

Table Order Service의 인프라 설계가 완료되었습니다. AWS 관리형 서비스를 활용한 단순하고 비용 효율적인 인프라로, 소규모 서비스에 적합하며 향후 확장 가능성을 고려했습니다.

**핵심 인프라**:
- 컴퓨팅: AWS EC2 t3.small (Nginx + FastAPI + React)
- 데이터베이스: AWS RDS PostgreSQL t3.micro
- 스토리지: AWS S3 (이미지), EBS (루트 볼륨)
- 네트워킹: VPC, Public/Private Subnet, Security Groups
- 보안: IAM, Secrets Manager, Let's Encrypt
- 모니터링: CloudWatch
- 배포: GitHub Actions + 수동 배포

**예상 비용**: $48-89/월

**다음 단계**: Deployment Architecture 정의
