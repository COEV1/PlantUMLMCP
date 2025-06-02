# PlantUMLMCP - PlantUML Model Communication Platform

PlantUML과 AI Host(Claude Desktop 등)를 연동하여 다이어그램을 쉽고 빠르게 생성, 편집, 관리할 수 있는 웹 기반 통합 플랫폼입니다.

## 🌟 주요 특징

- **✅ 오프라인 모드**: AI 연동 없이도 PlantUML 편집/렌더링 100% 동작
- **🤖 AI 연동**: Claude Desktop 등과 연동한 자동 다이어그램 생성 (Phase 2)
- **🎨 3-패널 레이아웃**: 파일 탐색 | 코드 편집 | 실시간 미리보기
- **⚡ 실시간 렌더링**: 코드 변경 시 즉시 다이어그램 업데이트
- **🌙 테마 지원**: 다크/라이트 모드 자동 전환
- **📁 파일 관리**: 로컬 파일 업로드/다운로드, 프로젝트 관리
- **🔧 고급 편집기**: Monaco Editor 기반 문법 하이라이팅, 자동완성

## 🚀 빠른 시작

### 1. 저장소 클론
```bash
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP
```

### 2. 자동 설치 (권장)
```bash
# Python 가상환경 활성화
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 자동 설치 실행
python scripts/install.py
```

### 3. 수동 설치
```bash
# Backend 설치
pip install -r requirements.txt

# Frontend 설치
cd frontend
npm install
npm run build
cd ..
```

### 4. 서버 실행
```bash
# Backend 서버 시작 (터미널 1)
cd backend
python main.py

# Frontend 개발 서버 시작 (터미널 2)  
cd frontend
npm run dev
```

### 5. 브라우저 접속
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000/docs

## 📋 시스템 요구사항

- **Python**: 3.8 이상
- **Node.js**: 16 이상
- **Java**: OpenJDK 11 이상 (PlantUML용, 선택사항)
- **브라우저**: Chrome 90+, Firefox 88+, Safari 14+

## 🏗️ 프로젝트 구조

```
PlantUMLMCP/
├── backend/                 # FastAPI 기반 백엔드 서버
│   ├── api/                # REST API 엔드포인트
│   ├── services/           # 비즈니스 로직 서비스
│   ├── models/             # 데이터 모델 및 스키마
│   └── main.py             # 서버 진입점
├── frontend/               # React.js + Vite 프론트엔드
│   ├── src/
│   │   ├── components/     # UI 컴포넌트
│   │   ├── services/       # API 클라이언트
│   │   ├── utils/          # 유틸리티 함수
│   │   └── hooks/          # 커스텀 React Hook
│   └── dist/               # 빌드 결과물
├── mcp_server/             # MCP 서버 (Phase 2)
├── docs/                   # 프로젝트 문서
├── scripts/                # 설치 및 배포 스크립트
└── tests/                  # 테스트 코드
```

## 🎯 주요 기능

### ✅ Phase 1 (MVP) - 완료
- **오프라인 PlantUML 편집기**: 네트워크 없이도 완전 동작
- **실시간 다이어그램 렌더링**: SVG, PNG, TXT 형식 지원
- **3-패널 사용자 인터페이스**: 직관적인 레이아웃
- **파일 관리 시스템**: 업로드, 다운로드, 목록 관리
- **Monaco Editor 통합**: 문법 하이라이팅, 자동완성
- **테마 시스템**: 다크/라이트 모드

### 🔄 Phase 2 (AI 연동) - 예정
- **Claude Desktop 연동**: MCP 프로토콜 기반
- **자연어 다이어그램 생성**: "사용자와 시스템 간 로그인 과정을 시퀀스 다이어그램으로"
- **AI 기반 개선 제안**: 다이어그램 최적화 및 수정 제안
- **다중 AI 모델 지원**: Claude, GPT 등 확장

### 📈 Phase 3 (고급 기능) - 계획
- **협업 기능**: 실시간 공유, 댓글, 버전 관리
- **템플릿 라이브러리**: 다양한 다이어그램 템플릿
- **플러그인 시스템**: 확장 가능한 기능 아키텍처

## 🛠️ 개발 도구

### 테스트 실행
```bash
# 통합 테스트
python scripts/integration_test.py

# Frontend 테스트
cd frontend
npm run lint
npm run build
```

### 개발 서버
```bash
# Backend (자동 리로드)
cd backend && python main.py

# Frontend (핫 리로드)
cd frontend && npm run dev
```

## 📚 API 문서

서버 실행 후 다음 URL에서 API 문서를 확인할 수 있습니다:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 주요 API 엔드포인트
- `GET /api/health` - 헬스체크
- `POST /api/plantuml/render` - PlantUML 렌더링
- `POST /api/plantuml/validate` - 문법 검증
- `GET /api/files/list` - 파일 목록
- `POST /api/files/upload` - 파일 업로드

## 🤝 기여하기

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 라이선스

MIT License - 자세한 내용은 [LICENSE](LICENSE) 파일을 참고하세요.

## 🐛 이슈 제보

문제나 제안사항이 있으시면 [GitHub Issues](https://github.com/foxywolf-hub/PlantUMLMCP/issues)를 통해 알려주세요.

## 👥 개발팀

- **프로젝트 매니저**: Foxywolf
- **AI 개발 파트너**: Claude Sonnet 4

---

**PlantUMLMCP**는 개발자와 분석가를 위한 강력하고 직관적인 다이어그램 작성 도구입니다. 
오프라인에서도 완벽하게 동작하며, AI와의 협업을 통해 더욱 효율적인 문서화 경험을 제공합니다.

⭐ **이 프로젝트가 유용하다면 Star를 눌러주세요!**
