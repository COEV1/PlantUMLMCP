# PlantUMLMCP 프로젝트 구조

## 전체 구조 개요

```
PlantUMLMCP/
├── backend/                 # FastAPI 기반 백엔드 서버
│   ├── api/                # API 라우터 및 엔드포인트
│   ├── services/           # 비즈니스 로직 서비스
│   ├── models/             # 데이터 모델 및 스키마
│   ├── utils/              # 유틸리티 함수들
│   ├── uploads/            # 업로드된 파일 저장소
│   ├── temp/               # 임시 파일 저장소
│   ├── main.py             # FastAPI 애플리케이션 진입점
│   ├── config.py           # 설정 관리
│   └── plantuml_engine.py  # PlantUML 처리 엔진
├── frontend/               # React.js 기반 프론트엔드
│   ├── src/
│   │   ├── components/     # 재사용 가능한 UI 컴포넌트
│   │   ├── services/       # API 호출 및 외부 서비스 연동
│   │   ├── utils/          # 유틸리티 함수들
│   │   ├── hooks/          # 커스텀 React Hook들
│   │   ├── App.jsx         # 메인 애플리케이션 컴포넌트
│   │   └── main.jsx        # React 앱 진입점
│   ├── public/             # 정적 파일들
│   ├── package.json        # Node.js 의존성 관리
│   └── vite.config.js      # Vite 빌드 설정
├── mcp_server/             # FastMCP 기반 MCP 서버
│   ├── __init__.py
│   ├── mcp_tools.py        # MCP 도구 정의
│   └── server.py           # MCP 서버 구현
├── docs/                   # 프로젝트 문서
│   ├── api/                # API 문서
│   ├── user-guide/         # 사용자 가이드
│   ├── architecture/       # 아키텍처 문서
│   └── research-notes/     # 개발 과정 연구 노트
├── tests/                  # 테스트 코드
│   ├── backend/            # 백엔드 테스트
│   ├── frontend/           # 프론트엔드 테스트
│   └── integration/        # 통합 테스트
├── scripts/                # 설치 및 배포 스크립트
│   ├── install.py          # 자동 설치 스크립트
│   ├── setup.sh            # 환경 설정 스크립트
│   └── deploy.py           # 배포 스크립트
├── .gitignore              # Git 무시 파일 설정
├── requirements.txt        # Python 의존성
├── package.json            # 프로젝트 메타데이터
└── README.md               # 프로젝트 설명서
```

## 주요 디렉토리 설명

### Backend (`/backend`)
FastAPI 기반의 백엔드 서버로, PlantUML 처리와 AI 연동을 담당합니다.

- **api/**: REST API 엔드포인트 정의
- **services/**: PlantUML 처리, 파일 관리, AI 연동 등의 비즈니스 로직
- **models/**: Pydantic 모델 및 데이터 스키마
- **utils/**: 공통 유틸리티 함수들
- **uploads/**: 사용자가 업로드한 .puml 파일들
- **temp/**: 렌더링 중 생성되는 임시 파일들

### Frontend (`/frontend`)
React.js + Vite 기반의 웹 인터페이스입니다.

- **components/**: 재사용 가능한 UI 컴포넌트
  - Editor: PlantUML 코드 편집기
  - Viewer: 다이어그램 뷰어
  - FileExplorer: 파일 탐색기
  - AIChat: AI 연동 채팅 인터페이스
- **services/**: API 호출 및 외부 서비스 연동
- **utils/**: 클라이언트 사이드 유틸리티
- **hooks/**: 커스텀 React Hook들

### MCP Server (`/mcp_server`)
FastMCP 프레임워크를 사용한 MCP(Model Context Protocol) 서버입니다.

- Claude Desktop 등 AI Host와의 연동을 담당
- PlantUML 생성 및 분석 도구 제공

### Docs (`/docs`)
프로젝트 관련 모든 문서가 저장됩니다.

- **api/**: API 명세서
- **user-guide/**: 사용자 가이드
- **architecture/**: 시스템 아키텍처 문서
- **research-notes/**: 개발 과정의 연구 노트

### Tests (`/tests`)
전체 테스트 코드가 체계적으로 구성됩니다.

- **backend/**: FastAPI 서버 테스트
- **frontend/**: React 컴포넌트 테스트
- **integration/**: 전체 시스템 통합 테스트

### Scripts (`/scripts`)
자동화 스크립트들이 포함됩니다.

- **install.py**: 원클릭 설치 스크립트
- **setup.sh**: 개발 환경 설정
- **deploy.py**: 배포 자동화

## 개발 워크플로우

1. **개발 환경 설정**: `scripts/setup.sh` 실행
2. **백엔드 개발**: `backend/` 디렉토리에서 FastAPI 개발
3. **프론트엔드 개발**: `frontend/` 디렉토리에서 React 개발
4. **MCP 서버 개발**: `mcp_server/` 디렉토리에서 AI 연동 개발
5. **테스트**: `tests/` 디렉토리에서 테스트 실행
6. **문서화**: `docs/` 디렉토리에 개발 과정 및 결과 문서화

## 실행 순서

1. 백엔드 서버 시작: `cd backend && python main.py`
2. 프론트엔드 개발 서버 시작: `cd frontend && npm run dev`
3. MCP 서버 시작 (AI 연동 시): `cd mcp_server && python server.py`

## 주요 설정 파일

- `requirements.txt`: Python 패키지 의존성
- `frontend/package.json`: Node.js 의존성
- `backend/config.py`: 백엔드 설정
- `frontend/vite.config.js`: 프론트엔드 빌드 설정
- `.gitignore`: Git 버전 관리 제외 파일

이 구조는 확장성과 유지보수성을 고려하여 설계되었으며, 
각 모듈이 독립적으로 개발 및 테스트될 수 있도록 구성되었습니다.
