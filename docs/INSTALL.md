# PlantUMLMCP 설치 가이드

## 📋 시스템 요구사항

### 필수 요구사항
- **Python**: 3.8 이상
- **Node.js**: 16.0 이상
- **npm**: 8.0 이상

### 권장 요구사항
- **Java**: OpenJDK 16 이상 (PlantUML 렌더링용)
  - **권장**: OpenJDK 17+ (최적 성능)
  - **최소**: OpenJDK 16+ (기본 기능 지원)
  - 설치 방법은 [Java 설치 가이드](#java-설치-가이드) 참조
- **Git**: 소스 설치 시 필요

### 선택 요구사항
- **Claude Desktop**: AI 연동 기능 사용 시 (Phase 2)
- **Docker**: 컨테이너 환경 사용 시

### 지원 운영체제
- **Windows**: Windows 10 이상
- **macOS**: macOS 10.15 (Catalina) 이상  
- **Linux**: Ubuntu 18.04, CentOS 8, Debian 10 이상

### 브라우저 호환성
- **Chrome**: 90 이상 (권장)
- **Firefox**: 88 이상
- **Safari**: 14 이상
- **Edge**: 90 이상

## ☕ Java 설치 가이드

PlantUML의 최적 성능과 고급 기능 사용을 위해 Java 16+ 설치가 필요합니다.

**호환성 정보:**
- **Java 16**: ✅ 기본 기능 지원 (최소 요구사항)
- **Java 17+**: ✅ 권장 (최적 성능 및 최신 기능)
- **Java 11 이하**: ❌ 지원되지 않음

### macOS Java 설치

#### 방법 1: Homebrew (권장)
```bash
# Homebrew 설치 (없는 경우)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Java 17 설치
brew install openjdk@17

# 환경변수 설정
echo 'export PATH="/opt/homebrew/opt/openjdk@17/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc

# 설치 확인
java -version
```

#### 방법 2: 직접 다운로드
1. [Eclipse Temurin](https://adoptium.net/temurin/releases/) 방문
2. `macOS` 선택 후 `JDK 17` 다운로드
3. `.pkg` 파일 실행하여 설치
4. 터미널에서 `java -version` 확인

### Windows Java 설치

#### 방법 1: winget (Windows 10/11)
```cmd
# 관리자 권한으로 PowerShell 실행
winget install EclipseAdoptium.Temurin.17.JDK

# 설치 확인 (새 터미널에서)
java -version
```

#### 방법 2: Chocolatey
```cmd
# Chocolatey 설치 (없는 경우)
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# Java 설치
choco install temurin17

# 설치 확인
java -version
```

#### 방법 3: 직접 다운로드
1. [Eclipse Temurin](https://adoptium.net/temurin/releases/) 방문
2. `Windows` 선택 후 `JDK 17` 다운로드
3. `.msi` 파일 실행하여 설치
4. 환경변수 자동 설정됨
5. 터미널에서 `java -version` 확인

### Linux Java 설치

#### Ubuntu/Debian
```bash
# 패키지 목록 업데이트
sudo apt update

# Java 17 설치
sudo apt install openjdk-17-jdk

# 설치 확인
java -version
```

#### CentOS/RHEL/Fedora
```bash
# Java 17 설치
sudo dnf install java-17-openjdk-devel
# 또는 구버전: sudo yum install java-17-openjdk-devel

# 설치 확인
java -version
```

#### Arch Linux
```bash
# Java 17 설치
sudo pacman -S jdk17-openjdk

# 설치 확인
java -version
```

### Java 설치 후 PlantUML 최적화 확인

```bash
# PlantUML 프로젝트 디렉토리에서
cd PlantUMLMCP

# Java 기반 PlantUML 테스트
echo "@startuml
Alice -> Bob: Hello
@enduml" > test.puml

# Java로 PlantUML 실행 (plantuml/plantuml.jar 자동 다운로드됨)
java -jar plantuml/plantuml.jar test.puml

# SVG 파일 생성 확인
ls -la test.svg
```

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

# 설치 시간이 오래 걸릴 수 있습니다 (2-5분)
# 특히 cryptography, Pillow 등 큰 패키지들이 포함되어 있습니다
```

**설치 확인:**
```bash
# 가상환경이 활성화되었는지 확인
which python
# 결과: /path/to/your/project/venv/bin/python

# 주요 패키지 임포트 테스트
python -c "import fastapi, uvicorn, plantuml; print('✅ Backend 설치 완료')"
```

### 4. Frontend 설치
```bash
cd frontend

# Node.js 의존성 설치
npm install

# Frontend 빌드 (프로덕션용)
npm run build

# 개발용으로 바로 실행하려면
# npm run dev

cd ..
```

**설치 확인:**
```bash
# 빌드 파일 확인
ls -la frontend/dist/
# 결과: index.html, assets/ 폴더 등이 있어야 함

# 개발 서버 빠른 테스트 (선택사항)
cd frontend && npm run dev
# Ctrl+C로 종료 후 cd ..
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

# 빌드 파일 확인
ls -la dist/

cd ..
```

**모든 검증이 완료되면:**
- ✅ Backend: Python 패키지들이 정상 임포트됨
- ✅ Frontend: node_modules 설치 및 dist/ 빌드 완료
- ✅ 설정: .env 파일 생성 (선택사항)

**문제 해결이 필요한 경우 [설치 문제 해결](#🔍-설치-문제-해결) 섹션을 참고하세요.**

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
완전 지원 |

---

## 🚀 빠른 설치 (권장)

### 원클릭 자동 설치

```bash
# 1. 저장소 클론
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP

# 2. 자동 설치 스크립트 실행
chmod +x scripts/quick_install.sh
./scripts/quick_install.sh
```

### Windows PowerShell 사용자
```powershell
# PowerShell 실행 정책 설정
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 저장소 클론 및 설치
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP
python scripts/install.py
```

### 설치 확인
```bash
# 서버 시작
python scripts/start.py

# 브라우저에서 확인
# http://localhost:5187
```

---

## 📋 단계별 설치

### 1단계: 필수 소프트웨어 설치

#### Python 설치
```bash
# macOS (Homebrew)
brew install python@3.11

# Ubuntu/Debian
sudo apt update
sudo apt install python3.11 python3.11-venv python3.11-pip

# CentOS/RHEL
sudo dnf install python3.11 python3.11-pip

# Windows
# https://www.python.org/downloads/ 에서 다운로드
```

#### Node.js 설치
```bash
# macOS (Homebrew)
brew install node@18

# Ubuntu/Debian
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# CentOS/RHEL
sudo dnf install nodejs npm

# Windows
# https://nodejs.org/en/download/ 에서 LTS 버전 다운로드
```

#### Git 설치 (선택)
```bash
# macOS (Homebrew)
brew install git

# Ubuntu/Debian
sudo apt install git

# CentOS/RHEL
sudo dnf install git

# Windows
# https://git-scm.com/download/win 에서 다운로드
```

### 2단계: 프로젝트 다운로드

#### Git 사용 (권장)
```bash
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP
```

#### ZIP 파일 다운로드
```bash
# GitHub에서 ZIP 다운로드 후
unzip PlantUMLMCP-main.zip
cd PlantUMLMCP-main
```

### 3단계: Python 환경 설정

```bash
# 가상환경 생성
python3 -m venv venv

# 가상환경 활성화
# Linux/macOS:
source venv/bin/activate

# Windows:
venv\Scripts\activate

# 의존성 설치
pip install --upgrade pip
pip install -r requirements.txt
```

### 4단계: Frontend 설정

```bash
# Frontend 디렉토리로 이동
cd frontend

# 의존성 설치
npm install

# 개발 빌드
npm run build

# 프로젝트 루트로 돌아가기
cd ..
```

### 5단계: 설정 파일 구성

```bash
# 환경 설정 파일 복사
cp .env.example .env

# 설정 파일 편집 (필요시)
# vim .env 또는 원하는 에디터로 편집
```

### 6단계: 서버 실행

```bash
# 통합 서버 시작
python scripts/start.py

# 또는 개별 서버 시작
# Backend (터미널 1)
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8002 --reload

# Frontend (터미널 2)
cd frontend && npm run dev
```

---

## 🐳 Docker 설치

### Docker Compose 사용 (권장)

```bash
# 저장소 클론
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP

# Docker Compose로 실행
docker-compose up -d
```

### Docker 수동 빌드

```bash
# 이미지 빌드
docker build -t plantumlmcp .

# 컨테이너 실행
docker run -d \
  -p 5187:5187 \
  -p 8002:8002 \
  -v $(pwd)/uploads:/app/uploads \
  --name plantumlmcp \
  plantumlmcp
```

### Docker 개발 환경

```bash
# 개발 환경 실행
docker-compose -f docker-compose.dev.yml up -d

# 로그 확인
docker-compose logs -f
```

---

## ☕ Java 설치 가이드

### Java가 필요한 이유
PlantUML의 최적 성능과 오프라인 사용을 위해 Java 17+ 설치를 권장합니다.

**Java 없이 사용하는 경우:**
- ⚠️ 온라인 PlantUML 서버 사용 (인터넷 연결 필요)
- ⚠️ 제한된 기능 및 느린 성능

**Java 설치 시 장점:**
- ✅ 완전한 오프라인 사용
- ✅ 최적 성능 및 빠른 렌더링
- ✅ 모든 PlantUML 기능 사용 가능

### Java 설치 방법

#### macOS
```bash
# Homebrew 사용
brew install openjdk@17

# 환경변수 설정
echo 'export PATH="/opt/homebrew/opt/openjdk@17/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc

# 또는 Oracle JDK
# https://www.oracle.com/java/technologies/downloads/
```

#### Ubuntu/Debian
```bash
# OpenJDK 17 설치
sudo apt update
sudo apt install openjdk-17-jdk

# 환경변수 확인
java -version
javac -version
```

#### CentOS/RHEL
```bash
# OpenJDK 17 설치
sudo dnf install java-17-openjdk java-17-openjdk-devel

# 환경변수 설정
sudo alternatives --config java
```

#### Windows
```bash
# Chocolatey 사용
choco install openjdk17

# 또는 수동 설치
# https://adoptium.net/temurin/releases/
```

### Java 설치 확인
```bash
# 버전 확인
java -version

# 예상 출력:
# openjdk version "17.0.7" 2023-04-18
# OpenJDK Runtime Environment (build 17.0.7+7)
# OpenJDK 64-Bit Server VM (build 17.0.7+7, mixed mode)
```

---

## 🔧 문제 해결

### 일반적인 설치 오류

#### 1. Python 모듈 설치 실패
```bash
# 오류: pip install 실패
# 해결: pip 업그레이드 후 재시도
python -m pip install --upgrade pip
pip install -r requirements.txt

# 또는 사용자 디렉토리에 설치
pip install --user -r requirements.txt
```

#### 2. Node.js 권한 오류
```bash
# 오류: EACCES permission denied
# 해결: npm 글로벌 디렉토리 변경
mkdir ~/.npm-global
npm config set prefix '~/.npm-global'
echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.bashrc
source ~/.bashrc
```

#### 3. 포트 충돌 오류
```bash
# 오류: Port 5187 already in use
# 해결: 포트 변경 또는 기존 프로세스 종료
# 포트 사용 중인 프로세스 확인
lsof -ti:5187 | xargs kill -9

# 또는 다른 포트 사용
export PORT=5188
npm run dev
```

#### 5. MCP 서버 JSON 파싱 오류 ⭐ (해결됨)
```bash
# 오류: "Unexpected non-whitespace character after JSON at position 4"
# 원인: MCP 서버가 STDERR로 로그를 출력하여 JSON-RPC 프로토콜 오염
# 해결: v2.0.1에서 수정 완료 - 로그를 파일로 리다이렉션

# 확인 방법: MCP 서버 직접 테스트
cd /Users/Donaldkim/Project/PlantUMLMCP
source venv/bin/activate
echo '{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "test", "version": "1.0.0"}}}' | MCP_ONLY=true python run_mcp_server.py

# 정상 응답 예시:
# {"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2024-11-05",...}}
```

#### 6. Claude Desktop 연결 실패
```bash
# 오류: MCP 서버가 연결되지 않음
# 해결 순서:
1. Claude Desktop 완전 종료
2. 설정 파일 확인: ~/Library/Application Support/Claude/claude_desktop_config.json
3. Python 경로가 정확한지 확인 (가상환경 경로 사용)
4. 환경변수 MCP_ONLY=true 추가
5. Claude Desktop 재시작

# 설정 파일 예시:
{
  "mcpServers": {
    "plantumlmcp": {
      "command": "/Users/사용자명/Project/PlantUMLMCP/venv/bin/python",
      "args": ["/Users/사용자명/Project/PlantUMLMCP/run_mcp_server.py"],
      "env": {
        "MCP_ONLY": "true"
      }
    }
  }
}
```
source venv/bin/activate
```

### 운영체제별 특수 사항

#### Windows 특수 사항
```bash
# Visual Studio Build Tools 설치 (일부 패키지 필요)
# https://visualstudio.microsoft.com/visual-cpp-build-tools/

# 또는 Microsoft C++ Build Tools 설치
npm install --global windows-build-tools
```

#### macOS 특수 사항
```bash
# Xcode Command Line Tools 설치
xcode-select --install

# Homebrew 설치 (없는 경우)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

#### Linux 특수 사항
```bash
# 개발 도구 설치
# Ubuntu/Debian
sudo apt install build-essential

# CentOS/RHEL
sudo dnf groupinstall 'Development Tools'
```

### 브라우저별 설정

#### Chrome 최적화
```bash
# Chrome 시작 옵션 (고성능)
google-chrome --disable-web-security --disable-features=VizDisplayCompositor
```

#### Firefox 설정
```
# about:config에서 다음 설정 변경
dom.webgl.disabled = false
gfx.webrender.enabled = true
```

---

## ⚙️ 고급 설정

### 환경 변수 설정

#### .env 파일 설정
```bash
# 기본 설정
NODE_ENV=development
PORT=5187
BACKEND_PORT=8002

# PlantUML 설정
PLANTUML_SERVER_URL=http://localhost:8080
PLANTUML_LIMIT_SIZE=65536

# 파일 업로드 설정
MAX_FILE_SIZE=104857600  # 100MB
UPLOAD_DIR=./uploads

# 로깅 설정
LOG_LEVEL=INFO
LOG_FILE=./logs/app.log
```

### 고급 Python 설정

#### requirements-dev.txt (개발용)
```txt
# 개발 도구
black==23.3.0
flake8==6.0.0
pytest==7.3.1
pytest-cov==4.1.0

# 타입 검사
mypy==1.4.1
types-requests==2.31.0

# 문서화
sphinx==7.0.1
sphinx-rtd-theme==1.2.2
```

#### 개발 환경 설정
```bash
# 개발 의존성 설치
pip install -r requirements-dev.txt

# 코드 포맷팅
black .

# 린팅
flake8 .

# 테스트 실행
pytest tests/
```

### 고급 Node.js 설정

#### package.json 스크립트 확장
```json
{
  "scripts": {
    "dev": "vite --port 5187",
    "build": "vite build",
    "preview": "vite preview",
    "test": "vitest",
    "test:ui": "vitest --ui",
    "lint": "eslint . --ext js,jsx",
    "lint:fix": "eslint . --ext js,jsx --fix",
    "type-check": "tsc --noEmit"
  }
}
```

### 프로덕션 배포 설정

#### Nginx 설정 예시
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5187;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /api {
        proxy_pass http://localhost:8002;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

#### systemd 서비스 설정
```ini
[Unit]
Description=PlantUMLMCP Service
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/PlantUMLMCP
ExecStart=/opt/PlantUMLMCP/venv/bin/python scripts/start.py
Restart=always

[Install]
WantedBy=multi-user.target
```

---

## 🎯 설치 후 확인

### 기능 테스트 체크리스트

#### 1. 기본 기능 확인
- [ ] 웹 페이지 로딩 (http://localhost:5187)
- [ ] 3-패널 레이아웃 표시
- [ ] 기본 PlantUML 코드 입력 및 렌더링
- [ ] 파일 업로드 기능
- [ ] SVG/PNG/TXT 내보내기

#### 2. 고급 기능 확인
- [ ] Monaco Editor 문법 하이라이팅
- [ ] 실시간 오류 검증
- [ ] 테마 전환 (다크/라이트)
- [ ] 템플릿 브라우저 동작
- [ ] 사용자 템플릿 생성

#### 3. 성능 테스트
- [ ] 다이어그램 렌더링 속도 (< 3초)
- [ ] 대용량 파일 처리 (10MB+)
- [ ] 메모리 사용량 확인
- [ ] 브라우저 호환성 테스트

### 설치 품질 검증

#### 자동 테스트 실행
```bash
# 통합 테스트
python scripts/integration_test.py

# Frontend 테스트
cd frontend && npm test

# Backend 테스트
cd backend && python -m pytest

# 성능 테스트
python scripts/performance_test.py
```

#### 수동 테스트 시나리오
```plantuml
@startuml
title 설치 확인 테스트

Alice -> Bob: Hello World!
Bob -> Alice: Hi there!

note right of Bob
  이 다이어그램이 정상적으로 
  렌더링되면 설치 성공!
end note
@enduml
```

### 설치 상태 보고서

#### 시스템 정보 수집
```bash
# 시스템 정보 스크립트
python scripts/system_info.py

# 예상 출력:
# Python: 3.11.4
# Node.js: 18.16.0
# Java: 17.0.7
# OS: macOS 13.4
# RAM: 16GB
# Disk: 500GB available
```

---

## 🆘 지원 및 도움말

### 설치 관련 문의

1. **GitHub Issues**: [설치 문제 신고](https://github.com/foxywolf-hub/PlantUMLMCP/issues/new?template=installation.md)
2. **Discussions**: [설치 관련 질문](https://github.com/foxywolf-hub/PlantUMLMCP/discussions)
3. **이메일**: foxywolf.hub@gmail.com

### 추가 리소스

- **FAQ**: [자주 묻는 질문](./FAQ.md)
- **사용자 가이드**: [완전 사용자 가이드](./COMPLETE_USER_GUIDE.md)
- **API 문서**: [API 레퍼런스](./API.md)
- **개발자 가이드**: [CONTRIBUTING.md](../CONTRIBUTING.md)

### 커뮤니티

- **위키**: [설치 팁 및 요령](https://github.com/foxywolf-hub/PlantUMLMCP/wiki)
- **예제 모음**: [샘플 다이어그램](https://github.com/foxywolf-hub/PlantUMLMCP/tree/main/examples)
- **업데이트**: [릴리스 노트](../CHANGELOG.md)

---

**🎉 설치 완료!**

이제 PlantUMLMCP를 사용하여 멋진 다이어그램을 만들어보세요!

문제가 발생하시면 언제든지 [GitHub Issues](https://github.com/foxywolf-hub/PlantUMLMCP/issues)를 통해 도움을 요청하세요.

---

*마지막 업데이트: 2025년 6월 13일*  
*버전: 1.0.0*  
*가이드 버전: 완전판*
