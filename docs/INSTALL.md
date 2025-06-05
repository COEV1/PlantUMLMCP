# PlantUMLMCP 설치 가이드

## 📋 시스템 요구사항

### 필수 요구사항
- **Python**: 3.8 이상
- **Node.js**: 16.0 이상
- **npm**: 8.0 이상

### 선택 요구사항
- **Java**: OpenJDK 11 이상 (PlantUML 고급 기능용)
- **Git**: 소스 설치 시 필요

### 지원 운영체제
- **Windows**: Windows 10 이상
- **macOS**: macOS 10.15 (Catalina) 이상  
- **Linux**: Ubuntu 18.04, CentOS 8, Debian 10 이상

### 브라우저 호환성
- **Chrome**: 90 이상 (권장)
- **Firefox**: 88 이상
- **Safari**: 14 이상
- **Edge**: 90 이상

## 🚀 빠른 설치 (권장)

### 1. 자동 설치 스크립트

```bash
# 1. 저장소 클론
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP

# 2. 가상환경 생성 및 활성화
python3 -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux  
source venv/bin/activate

# 3. 자동 설치 실행
python scripts/install.py
```

자동 설치 스크립트가 다음을 자동으로 처리합니다:
- Python 의존성 설치
- Node.js 패키지 설치
- Frontend 빌드
- 환경 설정 파일 생성
- 설치 검증

## 🔧 수동 설치

### 1. 저장소 클론
```bash
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP
```

### 2. Python 가상환경 설정
```bash
# 가상환경 생성
python3 -m venv venv

# 가상환경 활성화
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Backend 설치
```bash
# Python 의존성 설치
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Frontend 설치
```bash
cd frontend

# Node.js 의존성 설치
npm install

# Frontend 빌드
npm run build

cd ..
```

### 5. 설치 검증
```bash
# Backend 테스트
cd backend
python -c "import uvicorn, fastapi; print('Backend dependencies OK')"

# Frontend 테스트  
cd ../frontend
npm run lint
echo "Frontend setup OK"

cd ..
```

## 🐳 Docker 설치

### 1. Docker Compose 사용 (권장)
```bash
# 저장소 클론
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP

# Docker Compose로 실행
docker-compose up -d

# 접속 확인
# Frontend: http://localhost:5173
# Backend: http://localhost:8000
```

### 2. 개별 Docker 컨테이너
```bash
# Backend 컨테이너 빌드 및 실행
docker build -t plantumlmcp-backend ./backend
docker run -d -p 8000:8000 plantumlmcp-backend

# Frontend 컨테이너 빌드 및 실행
docker build -t plantumlmcp-frontend ./frontend  
docker run -d -p 5173:5173 plantumlmcp-frontend
```

## 🎯 실행 방법

### 개발 모드 실행
```bash
# 터미널 1: Backend 서버
cd backend
python main.py

# 터미널 2: Frontend 개발 서버
cd frontend  
npm run dev

# 브라우저에서 접속
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000/docs
```

### 프로덕션 모드 실행
```bash
# Frontend 빌드 (한 번만)
cd frontend
npm run build
cd ..

# 통합 서버 실행 
cd backend
python main.py --prod

# 브라우저에서 접속: http://localhost:8000
```

## 🔍 설치 문제 해결

### Python 관련 문제

**문제**: `python3` 명령어를 찾을 수 없음
```bash
# 해결: Python 설치 확인
python --version
# 또는
python3 --version

# Windows에서 Python 없을 때
winget install Python.Python.3.11
```

**문제**: pip 설치 오류
```bash
# 해결: pip 업그레이드
python -m pip install --upgrade pip

# 권한 문제 시
pip install --user -r requirements.txt
```

### Node.js 관련 문제

**문제**: npm 설치 오류
```bash
# 해결: Node.js 버전 확인
node --version
npm --version

# 캐시 정리
npm cache clean --force

# 의존성 재설치
rm -rf node_modules package-lock.json
npm install
```

**문제**: 빌드 오류
```bash
# 해결: 메모리 증가
export NODE_OPTIONS="--max-old-space-size=4096"
npm run build
```

### 포트 충돌 문제

**문제**: 포트 8000 또는 5173이 이미 사용 중
```bash
# 해결: 사용 중인 프로세스 확인
# Windows
netstat -ano | findstr :8000

# macOS/Linux  
lsof -i :8000

# 다른 포트로 실행
# Backend
uvicorn main:app --port 8001

# Frontend
npm run dev -- --port 5174
```

### 권한 문제

**Linux/macOS 권한 오류**
```bash
# 해결: 권한 조정
sudo chown -R $USER:$USER .
chmod +x scripts/*.sh
```

**Windows 권한 오류**
```cmd
# 해결: 관리자 권한으로 실행
# PowerShell을 관리자 권한으로 실행 후 설치
```

## 📊 설치 검증

### 자동 검증 스크립트
```bash
# 종합 검증
python scripts/verify_installation.py

# 기본 기능 테스트
python scripts/basic_test.py
```

### 수동 검증

1. **Backend 접속**: http://localhost:8000/health
   - 응답: `{"status": "healthy", "version": "1.0.0"}`

2. **API 문서 접속**: http://localhost:8000/docs
   - Swagger UI 정상 표시

3. **Frontend 접속**: http://localhost:5173
   - 3-패널 레이아웃 정상 표시

4. **기본 기능 테스트**:
   - 새 파일 생성 (Ctrl+N)
   - PlantUML 코드 입력
   - 실시간 렌더링 확인
   - 파일 저장 (Ctrl+S)

## 🔄 업데이트

### Git을 통한 업데이트
```bash
# 최신 코드 가져오기
git pull origin main

# 의존성 업데이트
pip install -r requirements.txt
cd frontend && npm install && npm run build && cd ..

# 서버 재시작
```

### 버전별 마이그레이션
```bash
# v1.0.0 → v1.1.0 (예정)
python scripts/migrate_v1_0_to_v1_1.py
```

## 🗑️ 제거

### 완전 제거
```bash
# 가상환경 비활성화
deactivate

# 프로젝트 폴더 삭제
rm -rf PlantUMLMCP

# Docker 정리 (Docker 설치한 경우)
docker-compose down
docker rmi plantumlmcp-backend plantumlmcp-frontend
```

## 📞 지원

설치 중 문제가 발생하면:

1. **GitHub Issues**: https://github.com/foxywolf-hub/PlantUMLMCP/issues
2. **설치 로그 제공**: `scripts/collect_logs.py` 실행 후 결과 첨부
3. **시스템 정보 제공**: OS, Python/Node 버전, 오류 메시지

---

**성공적인 설치를 위해 단계별로 천천히 진행하시기 바랍니다!** 🚀
