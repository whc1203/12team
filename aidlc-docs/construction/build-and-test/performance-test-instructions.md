# Performance Test Instructions - Table Order Service

## Overview

Performance tests는 시스템이 NFR 요구사항을 충족하는지 검증합니다:
- **Response Time**: < 1초 (95th percentile)
- **Throughput**: 50 concurrent users 지원
- **Error Rate**: < 1%
- **SSE Latency**: < 5초

---

## Prerequisites

### System Requirements
- Backend 서버 실행 (프로덕션 모드)
- PostgreSQL 데이터베이스 (충분한 테스트 데이터)
- Performance testing tool 설치

### Install Performance Testing Tools

```bash
# Option 1: k6 (권장)
# macOS
brew install k6

# Linux
sudo apt-get install k6

# Windows
choco install k6

# Option 2: Apache JMeter
# Download from https://jmeter.apache.org/download_jmeter.cgi
```

---

## Performance Requirements

### Response Time Targets
- **Menu List API**: < 500ms (95th percentile)
- **Order Creation API**: < 1000ms (95th percentile)
- **Order Status Update**: < 500ms (95th percentile)
- **SSE Connection**: < 5000ms (initial connection)

### Throughput Targets
- **Concurrent Users**: 50 users
- **Requests per Second**: 100 RPS (total)
- **Order Creation Rate**: 10 orders/second

### Resource Limits
- **CPU Usage**: < 70%
- **Memory Usage**: < 80%
- **Database Connections**: < 20 (connection pool limit)

---

## Setup Performance Test Environment

### 1. Prepare Production-like Environment

```bash
# Set production environment
export ENVIRONMENT="production"
export DATABASE_URL="postgresql://user:password@localhost/table_order_perf_db"

# Create performance test database
createdb table_order_perf_db

# Run migrations
cd backend
alembic upgrade head
```

### 2. Seed Performance Test Data

```bash
# Seed large dataset
python scripts/seed_performance_data.py

# Verify data volume
psql table_order_perf_db -c "SELECT COUNT(*) FROM menu_items;"  # Expected: 100+
psql table_order_perf_db -c "SELECT COUNT(*) FROM tables;"      # Expected: 50+
```

### 3. Start Backend in Production Mode

```bash
cd backend
source venv/bin/activate

# Start with production settings
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

---

## Performance Test Scenarios

### Scenario 1: Load Test - Menu List API

**Purpose**: 메뉴 목록 조회 API의 응답 시간 및 처리량 검증

#### k6 Test Script

Create `tests/performance/menu-list-load.js`:
```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

export let options = {
  stages: [
    { duration: '30s', target: 10 },  // Ramp-up to 10 users
    { duration: '1m', target: 50 },   // Ramp-up to 50 users
    { duration: '2m', target: 50 },   // Stay at 50 users
    { duration: '30s', target: 0 },   // Ramp-down to 0 users
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'],  // 95% of requests < 500ms
    http_req_failed: ['rate<0.01'],    // Error rate < 1%
  },
};

export default function () {
  const res = http.get('http://localhost:8000/api/customer/menu?store_id=1');
  
  check(res, {
    'status is 200': (r) => r.status === 200,
    'response time < 500ms': (r) => r.timings.duration < 500,
  });
  
  sleep(1);
}
```

#### Run Test
```bash
k6 run tests/performance/menu-list-load.js
```

#### Expected Output
```
     ✓ status is 200
     ✓ response time < 500ms

     checks.........................: 100.00% ✓ 10000 ✗ 0
     data_received..................: 15 MB   75 kB/s
     data_sent......................: 1.2 MB  6 kB/s
     http_req_duration..............: avg=245ms min=120ms med=230ms max=480ms p(95)=420ms
     http_req_failed................: 0.00%   ✓ 0     ✗ 10000
     http_reqs......................: 10000   50/s
     vus............................: 50      min=0 max=50
```

---

### Scenario 2: Stress Test - Order Creation

**Purpose**: 주문 생성 API의 최대 처리 용량 및 안정성 검증

#### k6 Test Script

Create `tests/performance/order-creation-stress.js`:
```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

export let options = {
  stages: [
    { duration: '1m', target: 20 },   // Ramp-up to 20 users
    { duration: '2m', target: 50 },   // Ramp-up to 50 users
    { duration: '2m', target: 100 },  // Stress: 100 users
    { duration: '1m', target: 0 },    // Ramp-down
  ],
  thresholds: {
    http_req_duration: ['p(95)<1000'], // 95% < 1s
    http_req_failed: ['rate<0.01'],
  },
};

export default function () {
  // Login first
  const loginRes = http.post('http://localhost:8000/api/customer/login', JSON.stringify({
    table_number: `${Math.floor(Math.random() * 50) + 1}`,
    store_id: 1
  }), {
    headers: { 'Content-Type': 'application/json' },
  });
  
  const sessionId = loginRes.json('session_id');
  
  // Create order
  const orderRes = http.post('http://localhost:8000/api/customer/orders', JSON.stringify({
    items: [
      { menu_item_id: Math.floor(Math.random() * 100) + 1, quantity: 2 }
    ]
  }), {
    headers: {
      'Content-Type': 'application/json',
      'X-Session-ID': sessionId
    },
  });
  
  check(orderRes, {
    'order created': (r) => r.status === 201,
    'response time < 1s': (r) => r.timings.duration < 1000,
  });
  
  sleep(2);
}
```

#### Run Test
```bash
k6 run tests/performance/order-creation-stress.js
```

---

### Scenario 3: Spike Test - Sudden Traffic Increase

**Purpose**: 갑작스러운 트래픽 증가 시 시스템 안정성 검증

#### k6 Test Script

Create `tests/performance/spike-test.js`:
```javascript
import http from 'k6/http';
import { check } from 'k6';

export let options = {
  stages: [
    { duration: '10s', target: 10 },   // Normal load
    { duration: '10s', target: 100 },  // Spike!
    { duration: '30s', target: 100 },  // Stay at spike
    { duration: '10s', target: 10 },   // Recovery
  ],
};

export default function () {
  const res = http.get('http://localhost:8000/api/customer/menu?store_id=1');
  check(res, { 'status is 200': (r) => r.status === 200 });
}
```

#### Run Test
```bash
k6 run tests/performance/spike-test.js
```

---

### Scenario 4: Endurance Test - Sustained Load

**Purpose**: 장시간 부하 상태에서 메모리 누수 및 성능 저하 검증

#### k6 Test Script

Create `tests/performance/endurance-test.js`:
```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

export let options = {
  stages: [
    { duration: '2m', target: 30 },    // Ramp-up
    { duration: '10m', target: 30 },   // Sustained load (10 minutes)
    { duration: '1m', target: 0 },     // Ramp-down
  ],
};

export default function () {
  const res = http.get('http://localhost:8000/api/customer/menu?store_id=1');
  check(res, { 'status is 200': (r) => r.status === 200 });
  sleep(1);
}
```

#### Run Test
```bash
k6 run tests/performance/endurance-test.js
```

**Monitor During Test**:
```bash
# Monitor memory usage
watch -n 5 'ps aux | grep uvicorn'

# Monitor database connections
watch -n 5 'psql -c "SELECT count(*) FROM pg_stat_activity;"'
```

---

## Analyze Performance Results

### 1. Review k6 Summary

**Key Metrics**:
- `http_req_duration`: 요청 응답 시간 (p95, p99)
- `http_req_failed`: 실패율
- `http_reqs`: 총 요청 수 및 RPS
- `vus`: Virtual Users (동시 사용자 수)

### 2. Check Backend Logs

```bash
# Check for errors
grep ERROR backend/logs/app.log

# Check slow queries
grep "duration > 1000ms" backend/logs/app.log
```

### 3. Database Performance Analysis

```bash
# Check slow queries
psql table_order_perf_db -c "SELECT query, mean_exec_time, calls FROM pg_stat_statements ORDER BY mean_exec_time DESC LIMIT 10;"

# Check connection pool usage
psql table_order_perf_db -c "SELECT count(*), state FROM pg_stat_activity GROUP BY state;"
```

---

## Performance Optimization

### If Response Time Exceeds Target

**Potential Causes**:
1. Slow database queries
2. N+1 query problem
3. Missing database indexes
4. Inefficient business logic

**Solutions**:
```bash
# Add database indexes
psql table_order_perf_db -c "CREATE INDEX idx_orders_table_id ON orders(table_id);"
psql table_order_perf_db -c "CREATE INDEX idx_order_items_order_id ON order_items(order_id);"

# Enable query optimization
# Review and optimize slow queries in services
```

### If Error Rate Exceeds Target

**Potential Causes**:
1. Database connection pool exhausted
2. Timeout errors
3. Concurrency issues (deadlocks)

**Solutions**:
```python
# Increase connection pool size (config/settings.py)
DATABASE_POOL_SIZE = 20  # Increase from 10
DATABASE_MAX_OVERFLOW = 10

# Increase timeout
DATABASE_POOL_TIMEOUT = 30  # seconds
```

---

## Troubleshooting

### Performance Test Fails with Connection Errors

**Cause**: Backend 서버가 과부하 상태이거나 연결 제한

**Solution**:
```bash
# Increase worker processes
uvicorn app.main:app --workers 8

# Check system limits
ulimit -n  # File descriptors
# Increase if needed: ulimit -n 4096
```

### Database Connection Pool Exhausted

**Cause**: 동시 요청이 connection pool 크기를 초과

**Solution**:
```python
# Increase pool size in settings.py
DATABASE_POOL_SIZE = 30
DATABASE_MAX_OVERFLOW = 20
```

### Memory Usage Increases Over Time

**Cause**: 메모리 누수 또는 캐시 미정리

**Solution**:
1. Profile memory usage: `memory_profiler`
2. Check for unclosed database connections
3. Review caching logic

---

## Performance Test Checklist

- [ ] Performance test database 생성 및 데이터 seeding
- [ ] Backend 서버 프로덕션 모드로 실행
- [ ] Load test 실행 (Menu List API)
- [ ] Stress test 실행 (Order Creation)
- [ ] Spike test 실행
- [ ] Endurance test 실행 (10분)
- [ ] 모든 thresholds 통과 (p95 < target)
- [ ] Error rate < 1%
- [ ] 메모리 누수 없음

---

## Test Results Summary

### Expected Results
- **Load Test**: p95 < 500ms, 0% errors
- **Stress Test**: p95 < 1000ms, < 1% errors
- **Spike Test**: System recovers, no crashes
- **Endurance Test**: Stable performance, no memory leaks

### Performance Report Location
- **k6 Results**: Console output
- **Backend Logs**: `backend/logs/app.log`
- **Database Stats**: `pg_stat_statements`

---

## Next Steps

After successful performance test execution:
1. Review performance metrics and identify bottlenecks
2. Optimize slow queries and inefficient code
3. Rerun tests to validate improvements
4. Update `build-and-test-summary.md` with results
