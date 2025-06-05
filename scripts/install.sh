#!/bin/bash
# PlantUMLMCP Linux/macOS 설치 스크립트

set -e

echo "======================================"
echo "PlantUMLMCP 자동 설치 시작"
echo "======================================"

# Python 설치 확인
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3이 설치되지 않았습니다"
    echo "패키지 매니저를 통해 Python 3.8+ 를 설치해주세요"
    echo ""
    echo "Ubuntu/Debian: sudo apt install python3 python3-pip python3-venv"
    echo "CentOS/RHEL:   sudo yum install python3 python3-pip"
    echo "macOS:         brew install python3"
    exit 1
fi

# Node.js 설치 확인
if ! command -v node &> /dev/null; then
    echo "❌ Node.js가 설치되지 않았습니다"
    echo "https://nodejs.org에서 Node.js 16+ 를 설치하거나"
    echo "패키지 매니저를 통해 설치해주세요"
    echo ""
    echo "Ubuntu/Debian: curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -"
    echo "               sudo apt-get install -y nodejs"
    echo "macOS:         brew install node"
    exit 1
fi

# 권한 확인 및 스크립트 실행 가능하게 만들기
chmod +x scripts/start.sh

# 설치 스크립트 실행
echo "Python 설치 스크립트 실행 중..."
python3 scripts/install.py

if [ $? -eq 0 ]; then
    echo ""
    echo "======================================"
    echo "설치 완료!"
    echo "======================================"
    echo ""
    echo "서버 시작:"
    echo "  ./scripts/start.sh"
    echo ""
    echo "수동 시작:"
    echo "  source venv/bin/activate"
    echo "  cd backend && python main.py &"
    echo "  cd frontend && npm run dev"
    echo ""
else
    echo "❌ 설치 실패!"
    exit 1
fi
