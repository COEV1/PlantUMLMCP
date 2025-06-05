# PlantUMLMCP Makefile
# 공통 명령어들을 쉽게 실행할 수 있는 Makefile

.PHONY: help install start dev prod test clean docker-build docker-dev docker-prod

# 기본 목표
.DEFAULT_GOAL := help

help: ## 사용 가능한 명령어 목록 표시
	@echo "PlantUMLMCP 사용 가능한 명령어:"
	@echo ""
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)
	@echo ""

install: ## 자동 설치 실행
	@echo "🚀 PlantUMLMCP 자동 설치 시작..."
	@python3 scripts/install.py

start: ## 서버 시작 (개발 모드)
	@echo "🎯 개발 서버 시작..."
	@python3 scripts/start.py

dev: start ## 개발 서버 시작 (start와 동일)

prod: ## 프로덕션 서버 시작
	@echo "🏭 프로덕션 서버 시작..."
	@python3 scripts/start.py prod

test: ## 모든 테스트 실행
	@echo "🧪 테스트 실행 중..."
	@cd backend && python -m pytest
	@cd frontend && npm test

test-backend: ## Backend 테스트만 실행
	@echo "🐍 Backend 테스트 실행..."
	@cd backend && python -m pytest

test-frontend: ## Frontend 테스트만 실행
	@echo "⚛️  Frontend 테스트 실행..."
	@cd frontend && npm test

lint: ## 코드 린트 검사
	@echo "🔍 코드 품질 검사..."
	@cd frontend && npm run lint

lint-fix: ## 코드 린트 자동 수정
	@echo "🔧 코드 자동 수정..."
	@cd frontend && npm run lint:fix

build: ## Frontend 빌드
	@echo "🏗️  Frontend 빌드..."
	@cd frontend && npm run build

clean: ## 빌드 결과물 및 임시 파일 정리
	@echo "🧹 정리 중..."
	@rm -rf frontend/dist
	@rm -rf frontend/node_modules
	@rm -rf venv
	@rm -rf __pycache__
	@rm -rf .pytest_cache
	@rm -rf *.log

# Docker 관련 명령어
docker-build: ## Docker 이미지 빌드
	@echo "🐳 Docker 이미지 빌드..."
	@docker build -t plantumlmcp .

docker-dev: ## Docker 개발 환경 시작
	@echo "🐳 Docker 개발 환경 시작..."
	@docker-compose --profile dev up

docker-prod: ## Docker 프로덕션 환경 시작
	@echo "🐳 Docker 프로덕션 환경 시작..."
	@docker-compose --profile production up -d

docker-down: ## Docker 컨테이너 중지
	@echo "🐳 Docker 컨테이너 중지..."
	@docker-compose down

docker-logs: ## Docker 로그 확인
	@echo "📋 Docker 로그 확인..."
	@docker-compose logs -f

# 릴리스 관련 명령어
release-check: ## 릴리스 준비 상태 확인
	@echo "📋 릴리스 준비 상태 확인..."
	@python3 scripts/verify_release.py

git-tag: ## Git 태그 생성 (v1.0.0)
	@echo "🏷️  Git 태그 생성..."
	@git tag -a v1.0.0 -m "Release v1.0.0 - MVP"
	@git push origin v1.0.0

# 유지보수 명령어
update-deps: ## 의존성 업데이트
	@echo "📦 의존성 업데이트..."
	@pip install --upgrade -r requirements.txt
	@cd frontend && npm update

security-check: ## 보안 취약점 검사
	@echo "🔒 보안 검사..."
	@pip install safety
	@safety check -r requirements.txt
	@cd frontend && npm audit

backup: ## 프로젝트 백업
	@echo "💾 프로젝트 백업..."
	@tar -czf plantumlmcp-backup-$(shell date +%Y%m%d).tar.gz \
		--exclude=node_modules \
		--exclude=venv \
		--exclude=__pycache__ \
		--exclude=.git \
		.

# 개발 도구
serve-docs: ## 문서 서버 시작
	@echo "📚 문서 서버 시작..."
	@python3 -m http.server 8080 --directory docs

monitor: ## 시스템 모니터링
	@echo "📊 시스템 모니터링..."
	@python3 scripts/monitor.py

# 환경별 설치
install-dev: ## 개발 환경 의존성 설치
	@echo "🛠️  개발 환경 설치..."
	@pip install -r requirements-dev.txt

install-prod: ## 프로덕션 환경 의존성만 설치
	@echo "🏭 프로덕션 환경 설치..."
	@pip install -r requirements.txt

# 정보 표시
status: ## 프로젝트 상태 정보
	@echo "📊 PlantUMLMCP 상태:"
	@echo "   Python: $(shell python3 --version)"
	@echo "   Node.js: $(shell node --version 2>/dev/null || echo 'Not installed')"
	@echo "   가상환경: $(shell [ -d venv ] && echo '✅ 존재' || echo '❌ 없음')"
	@echo "   Frontend 빌드: $(shell [ -d frontend/dist ] && echo '✅ 완료' || echo '❌ 필요')"

version: ## 버전 정보 표시
	@echo "PlantUMLMCP v1.0.0"
	@echo "https://github.com/foxywolf-hub/PlantUMLMCP"
