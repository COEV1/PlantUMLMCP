#!/bin/bash
# PlantUMLMCP Linux/macOS 시작 스크립트

set -e

echo "======================================"
echo "PlantUMLMCP 서버 시작"
echo "======================================"

# 가상환경 확인
if [ ! -f "venv/bin/python" ]; then
    echo "❌ 가상환경이 없습니다"
    echo "./scripts/install.sh를 먼저 실행해주세요"
    exit 1
fi

# Backend 확인
if [ ! -f "backend/main.py" ]; then
    echo "❌ backend/main.py를 찾을 수 없습니다"
    exit 1
fi

# 시작 스크립트 실행
echo "Python 시작 스크립트 실행 중..."
python3 scripts/start.py "$@"
