# PlantUMLMCP Docker 설정
# 멀티 스테이지 빌드로 최적화된 컨테이너 이미지

# Stage 1: Node.js 빌드 스테이지
FROM node:18-alpine AS frontend-builder

WORKDIR /app/frontend

# package.json과 package-lock.json 복사
COPY frontend/package*.json ./

# npm 의존성 설치
RUN npm ci --only=production

# 소스 코드 복사
COPY frontend/ ./

# Frontend 빌드
RUN npm run build

# Stage 2: Python 백엔드 스테이지  
FROM python:3.11-slim AS backend-builder

# Java 설치 (PlantUML용)
RUN apt-get update && apt-get install -y \
    openjdk-11-jre-headless \
    graphviz \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# requirements.txt 복사 및 Python 의존성 설치
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 3: 최종 실행 이미지
FROM python:3.11-slim

# 시스템 의존성 설치
RUN apt-get update && apt-get install -y \
    openjdk-11-jre-headless \
    graphviz \
    && rm -rf /var/lib/apt/lists/*

# 비루트 사용자 생성
RUN useradd --create-home --shell /bin/bash plantuml

WORKDIR /app

# Python 의존성 복사
COPY --from=backend-builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=backend-builder /usr/local/bin /usr/local/bin

# Backend 소스 복사
COPY backend/ ./backend/

# Frontend 빌드 결과 복사
COPY --from=frontend-builder /app/frontend/dist ./frontend/dist/

# 설정 파일 복사
COPY requirements.txt .
COPY package.json .

# 권한 설정
RUN chown -R plantuml:plantuml /app

# 사용자 전환
USER plantuml

# 포트 노출
EXPOSE 8000

# 환경 변수
ENV PYTHONPATH=/app
ENV NODE_ENV=production
ENV PLANTUML_JAVA_PATH=/usr/bin/java

# 헬스체크
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/api/health || exit 1

# 서버 시작
CMD ["python", "backend/main.py", "--host", "0.0.0.0", "--port", "8000"]
