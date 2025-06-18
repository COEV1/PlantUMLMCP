# PlantUMLMCP 포트 변경 및 통합 시작 시스템 구축

## 작업 개요
- **목표**: 백엔드 포트를 8101으로 변경하고, MCP 서버 구동 시 프론트엔드도 함께 시작되도록 통합 시스템 구축  
- **최종 포트**: 8101 (포트 충돌로 인한 8100 → 8101 이전 완료)
- **작업일**: 2025년 6월 18일
- **작업자**: Foxywolf & Claude Sonnet 4

## 변경사항 요약

### 1. 백엔드 포트 변경 (8000 → 8101)

#### 1.1 설정 파일 수정
- **파일**: `backend/config.py`
- **변경**: `PORT: int = 8101`

#### 1.2 환경 변수 파일 업데이트
- **파일**: `.env`, `.env.example`
- **변경**: `PORT=8101`

#### 1.3 프론트엔드 프록시 설정 수정
- **파일**: `frontend/vite.config.js`
- **변경**: `target: 'http://127.0.0.1:8101'`

#### 1.4 CORS 설정 업데이트
- **파일**: `backend/config.py`
- **추가**: `"http://localhost:8101", "http://127.0.0.1:8101"`

#### 1.5 시작 스크립트 수정
- **파일**: `scripts/start.py`
- **변경**: Backend URL 포트 8101으로 수정

#### 1.6 Docker 설정 업데이트
- **파일**: `docker-compose.yml`
- **변경**: 모든 8000 포트를 8101으로 변경

#### 1.7 문서 업데이트
- **파일**: `README.md`
- **변경**: Backend API URL을 http://localhost:8101/docs로 수정

### 2. 통합 MCP 서버 구축

#### 2.1 `run_mcp_server.py` 개선
**주요 변경사항**:
- 백엔드 서버 자동 시작 (별도 스레드)
- 프론트엔드 개발 서버 자동 시작 (별도 스레드)
- 프로세스 정리 기능 추가
- 시그널 핸들링 개선

**핵심 기능**:
```python
def start_backend_server():
    """백엔드 서버 시작"""
    global backend_process
    backend_process = subprocess.Popen([venv_python, backend_script])

def start_frontend_server():
    """프론트엔드 개발 서버 시작"""  
    global frontend_process
    frontend_process = subprocess.Popen(["npm", "run", "dev"], cwd=frontend_dir)

def cleanup_processes():
    """프로세스 정리"""
    # 백엔드, 프론트엔드 프로세스 안전 종료
```

## 테스트 결과

### 성공 지표
✅ **백엔드 서버**: http://127.0.0.1:8101 정상 동작
✅ **프론트엔드 서버**: http://localhost:5173 정상 동작  
✅ **API 엔드포인트**: `/api/health` 응답 정상
✅ **통합 시작**: `python3 run_mcp_server.py` 로 모든 서버 시작 성공
✅ **웹 UI 테스트**: Playwright를 통한 End-to-End 테스트 완료

### 검증 명령어
```bash
# 백엔드 API 테스트
curl http://localhost:8101/api/health
# 응답: {"status":"healthy","service":"PlantUMLMCP Backend","version":"1.0.0"}

# 프론트엔드 테스트  
curl -I http://localhost:5173
# 응답: HTTP/1.1 200 OK

# 포트 사용 확인
lsof -i :8101  # 백엔드
lsof -i :5173  # 프론트엔드
```

## 사용 방법

### 1. 통합 서버 시작 (권장)
```bash
cd /Users/donaldkim/Project/PlantUMLMCP
python3 run_mcp_server.py
```

**시작 메시지**:
```
✅ Backend server started (PID: XXXX) on http://127.0.0.1:8101
✅ Frontend server started (PID: XXXX) on http://localhost:5173
🚀 PlantUMLMCP integrated server started:
   • MCP Server: stdio protocol
   • Backend API: http://127.0.0.1:8101  
   • Frontend UI: http://localhost:5173
```

### 2. 개별 서버 시작
```bash
# 백엔드만 시작
cd backend && python main.py

# 프론트엔드만 시작  
cd frontend && npm run dev
```

### 3. 기존 시작 스크립트 사용
```bash
make dev
# 또는
python scripts/start.py
```

## 기술적 개선사항

### 1. 자동화된 프로세스 관리
- 백엔드와 프론트엔드를 별도 스레드에서 실행
- 프로세스 종료 시 자동 정리 (SIGINT, SIGTERM 핸들링)
- 서버 시작 검증 로직 추가

### 2. 오류 처리 강화
- 각 서버의 시작 실패 감지
- 가상환경 경로 자동 감지 (Windows/macOS 호환)
- Graceful shutdown 구현

### 3. 로깅 시스템 
- MCP 서버 로그를 파일로 리다이렉션
- 사용자에게는 깔끔한 시작 메시지 표시
- 개발자를 위한 상세 로그는 `mcp_server.log`에 저장

## 연구소장님을 위한 혁신 포인트

### 1. 원클릭 통합 시작
- MCP 서버 하나 실행으로 전체 시스템 동작
- Claude Desktop 연동과 웹UI 동시 제공
- 개발자 경험(DX) 극대화

### 2. 포트 최적화 
- 8101번 포트로 백엔드 분리
- 다른 서비스와의 충돌 방지
- 기업 환경에서의 포트 정책 준수

### 3. 확장 가능한 아키텍처
- 마이크로서비스 패턴 적용
- 각 컴포넌트 독립 실행 가능
- 향후 클러스터 배포 대비

## 향후 개선 계획

### 1. 헬스체크 강화
- 서버 간 의존성 체크
- 자동 재시작 기능
- 모니터링 대시보드 추가

### 2. 배포 자동화  
- CI/CD 파이프라인 구축
- Docker 이미지 자동 빌드
- Kubernetes 배포 준비

### 3. 보안 강화
- API 키 관리 시스템
- HTTPS 기본 설정
- 방화벽 정책 자동 설정

## 결론

백엔드 포트를 8101으로 변경하고 MCP 서버와 통합하여 사용자 경험을 크게 개선했습니다. 이제 하나의 명령어로 전체 PlantUMLMCP 시스템을 시작할 수 있으며, 개발 및 운영 효율성이 대폭 향상되었습니다.

특히 AI와의 협업 환경에서 이런 통합된 시작 시스템은 연구소의 신기술 접목 목표에 부합하는 혁신적인 접근이라고 판단됩니다.

## 업데이트 이력
- **2025.06.18**: 포트 충돌로 인한 8100 → 8101 이전 (Playwright 테스트 완료)
