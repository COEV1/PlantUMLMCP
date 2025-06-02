# PlantUMLMCP - PlantUML Model Communication Platform

PlantUML과 AI Host(Claude Desktop 등)를 연동하여 다이어그램을 쉽고 빠르게 생성, 편집, 관리할 수 있는 웹 기반 통합 플랫폼입니다.

## 주요 특징

- **오프라인 모드**: AI 연동 없이도 PlantUML 편집/렌더링 100% 동작
- **AI 연동**: Claude Desktop 등과 연동한 자동 다이어그램 생성
- **웹 인터페이스**: 사용자 친화적인 3-패널 레이아웃
- **로컬 설치**: GitHub에서 다운로드하여 로컬 환경에 설치 가능

## 프로젝트 구조

```
PlantUMLMCP/
├── backend/        # FastAPI 기반 백엔드 서버
├── frontend/       # React.js 기반 프론트엔드
├── mcp_server/     # FastMCP 기반 MCP 서버
├── docs/           # 프로젝트 문서
├── tests/          # 테스트 코드
├── scripts/        # 설치 및 배포 스크립트
└── README.md       # 프로젝트 설명
```

## 설치 방법

### 1. 저장소 클론
```bash
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP
```

### 2. Python 가상환경 생성
```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. 의존성 설치
```bash
pip install -r requirements.txt
cd frontend && npm install
```

### 4. 실행
```bash
# 백엔드 서버 실행
cd backend && python main.py

# 프론트엔드 개발 서버 실행 (새 터미널)
cd frontend && npm start
```

## 개발 환경

- Python 3.8+
- Node.js 16+
- PlantUML (Java 필요)

## 라이선스

MIT License

## 기여하기

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 문의

프로젝트 관련 문의는 GitHub Issues를 통해 해주세요.
