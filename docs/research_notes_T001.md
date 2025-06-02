# Task 001: 프로젝트 구조 설정 - 연구노트

**작업 일시**: 2025년 6월 2일  
**담당자**: Foxywolf & Claude Sonnet 4  
**Task ID**: T001  

## 📋 작업 개요

PlantUMLMCP 프로젝트의 기본 구조를 설정하고, 개발 환경의 기반을 마련하는 작업입니다.

## 🎯 작업 목표

1. GitHub 저장소 연동
2. 로컬 디렉토리 구조 생성
3. 기본 프로젝트 파일 생성
4. Git 저장소 초기화

## 📁 생성된 디렉토리 구조

```
PlantUMLMCP/
├── backend/          # FastAPI 백엔드 서버
├── frontend/         # React.js 프론트엔드
├── mcp_server/       # FastMCP 서버 (AI 연동)
├── docs/             # 프로젝트 문서화
├── tests/            # 테스트 파일들
├── scripts/          # 설치 및 배포 스크립트
├── .git/             # Git 저장소
├── .gitignore        # Git 무시 파일
├── README.md         # 프로젝트 설명서
└── Tasks.json        # 진척 관리 파일
```

## 📝 생성된 파일들

### 1. README.md
- 프로젝트 전체 개요 및 소개
- 아키텍처 설명 (React.js + FastAPI + FastMCP)
- 설치 및 실행 방법
- 개발 진행 단계 (3 Phase)
- 기여 가이드 및 라이선스 정보

### 2. .gitignore
- Python 관련 파일 제외 (\_\_pycache\_\_, venv/)
- Node.js 관련 파일 제외 (node_modules/, build/)
- IDE 및 OS 관련 파일 제외
- 환경 변수 및 로그 파일 제외
- PlantUML 임시 파일 제외

### 3. Tasks.json
- 프로젝트 메타데이터
- 3단계 개발 Phase 정보
- 현재 Task 추적 정보

## 🔧 기술적 결정사항

### 1. 디렉토리 구조 설계
- **모듈러 설계**: backend, frontend, mcp_server 분리
- **확장성 고려**: docs, tests, scripts 폴더 사전 생성
- **표준 규칙**: Python/Node.js 프로젝트 관례 준수

### 2. Git 저장소 설정
- 저장소 위치: `/Users/donaldkim/Project/PlantUMLMCP`
- 원격 저장소: `https://github.com/foxywolf-hub/PlantUMLMCP`
- 기본 브랜치: master (차후 main으로 변경 가능)

## 🚀 다음 단계

1. **원격 저장소 연결**: GitHub 저장소와 로컬 연결
2. **개발 환경 설정**: Python 가상환경 및 FastAPI 설정
3. **React.js 프로젝트 초기화**: 프론트엔드 기본 구조

## 📊 진행 상황

- ✅ 로컬 디렉토리 구조 생성
- ✅ 기본 파일 생성 (README, .gitignore, Tasks.json)
- ✅ Git 저장소 초기화
- ⏳ GitHub 원격 저장소 연결 (다음 커밋에서 진행)

## 🔍 검토 사항

1. **폴더 구조 적절성**: 3-tier 아키텍처에 맞는 구조인지 확인
2. **.gitignore 완성도**: 필요한 파일들이 모두 제외되었는지 검토
3. **README 정확성**: 프로젝트 목표와 기술 스택이 정확히 반영되었는지 확인

## 🎯 성공 기준

- [x] 체계적인 폴더 구조 생성
- [x] 프로젝트 문서화 완료
- [x] Git 저장소 준비 완료
- [ ] 원격 저장소 연결 (다음 단계)

---

**다음 연구노트**: Task 002 - 개발 환경 설정
