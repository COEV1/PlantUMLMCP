# PlantUMLMCP

PlantUML Model Communication Platform - AI와 협업하여 PlantUML 다이어그램을 쉽고 빠르게 생성, 편집, 관리할 수 있는 웹 기반 통합 플랫폼

## 🎯 프로젝트 개요

PlantUMLMCP는 오프라인에서도 완전히 동작하는 PlantUML 편집기이며, 선택적으로 Claude Desktop 등 AI Host와 연동하여 자연어를 통한 다이어그램 생성 기능을 제공합니다.

## 🏗️ 아키텍처

- **Frontend**: React.js 기반 SPA
- **Backend**: Python FastAPI  
- **MCP Server**: FastMCP 프레임워크
- **PlantUML Engine**: plantuml-python 라이브러리
- **AI Integration**: MCP 프로토콜을 통한 Claude Desktop 연동

## 📁 프로젝트 구조

```
PlantUMLMCP/
├── backend/          # FastAPI 백엔드 서버
├── frontend/         # React.js 프론트엔드
├── mcp_server/       # FastMCP 서버 (AI 연동)
├── docs/             # 프로젝트 문서화
├── tests/            # 테스트 파일들
├── scripts/          # 설치 및 배포 스크립트
└── README.md         # 프로젝트 설명
```

## 🚀 주요 기능

### 핵심 기능 (오프라인 동작)
- ✅ PlantUML 코드 편집기 (문법 하이라이팅)
- ✅ 실시간 다이어그램 렌더링 (SVG, PNG)
- ✅ 로컬 파일 관리 (저장, 불러오기, 내보내기)
- ✅ 3-패널 인터페이스 (파일 탐색기, 편집기, 뷰어)

### AI 연동 기능 (온라인 선택)
- 🔄 자연어를 통한 PlantUML 생성
- 🔄 다이어그램 개선 제안
- 🔄 코드 설명 및 분석

## 🛠️ 개발 환경 설정

### 요구사항
- Python 3.8+
- Node.js 16+
- Java 11+ (PlantUML 실행용)

### 설치 방법
```bash
# 저장소 클론
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP

# 백엔드 설정
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 프론트엔드 설정
cd ../frontend
npm install

# 개발 서버 실행
npm run dev
```

## 📝 개발 진행 상황

프로젝트는 3단계로 나누어 개발됩니다:

1. **Phase 1 (MVP)**: 오프라인 기본 기능 (4주)
2. **Phase 2 (AI 연동)**: FastMCP를 통한 AI 기능 (6주) 
3. **Phase 3 (고급 기능)**: 템플릿, 협업, 최적화 (8주)

현재 진행 상황은 `Tasks.json` 파일에서 확인할 수 있습니다.

## 🤝 기여하기

이 프로젝트는 오픈소스입니다. 기여를 환영합니다!

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

## 👥 개발팀

- **Foxywolf**: 프로젝트 매니저 & 기획
- **Claude Sonnet 4**: AI 개발 파트너

---

**개발 시작일**: 2025년 6월 2일  
**Repository**: https://github.com/foxywolf-hub/PlantUMLMCP.git  
**Local Path**: ~/Project/PlantUMLMCP
