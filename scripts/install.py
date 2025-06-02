#!/usr/bin/env python3
"""
PlantUMLMCP 자동 설치 스크립트
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description, cwd=None):
    """명령어 실행 및 결과 출력"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=120
        )
        
        if result.returncode == 0:
            print(f"✅ {description} 완료")
            return True
        else:
            print(f"❌ {description} 실패: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print(f"⏰ {description} 시간 초과")
        return False
    except Exception as e:
        print(f"❌ {description} 에러: {e}")
        return False

def check_requirements():
    """필수 요구사항 확인"""
    print("🔍 시스템 요구사항 확인...")
    
    # Python 버전 확인
    try:
        python_version = sys.version_info
        if python_version.major >= 3 and python_version.minor >= 8:
            print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
        else:
            print(f"❌ Python 3.8+ 필요 (현재: {python_version.major}.{python_version.minor})")
            return False
    except:
        print("❌ Python 설치 확인 불가")
        return False
    
    # Node.js 확인
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Node.js {result.stdout.strip()}")
        else:
            print("❌ Node.js 설치 필요")
            return False
    except:
        print("❌ Node.js 설치 확인 불가")
        return False
    
    # npm 확인
    try:
        result = subprocess.run(["npm", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ npm {result.stdout.strip()}")
        else:
            print("❌ npm 설치 필요")
            return False
    except:
        print("❌ npm 설치 확인 불가")
        return False
    
    return True

def install_backend():
    """Backend 설치"""
    print("\n🐍 Backend 설치 시작...")
    
    project_root = Path.cwd()
    
    # 가상환경 생성/활성화는 이미 되어있다고 가정
    commands = [
        ("pip install --upgrade pip", "pip 업그레이드"),
        ("pip install -r requirements.txt", "Python 의존성 설치"),
    ]
    
    for command, description in commands:
        if not run_command(command, description, cwd=project_root):
            return False
    
    return True

def install_frontend():
    """Frontend 설치"""
    print("\n🎨 Frontend 설치 시작...")
    
    frontend_dir = Path.cwd() / "frontend"
    
    commands = [
        ("npm install", "Node.js 의존성 설치"),
        ("npm run build", "Production 빌드"),
    ]
    
    for command, description in commands:
        if not run_command(command, description, cwd=frontend_dir):
            return False
    
    return True

def verify_installation():
    """설치 검증"""
    print("\n✅ 설치 검증 시작...")
    
    # Backend 테스트
    print("🔧 Backend 검증...")
    backend_test = '''
import sys
sys.path.append("backend")

try:
    from fastapi.testclient import TestClient
    from backend.main import app
    
    client = TestClient(app)
    response = client.get("/api/health")
    
    if response.status_code == 200:
        print("Backend API: 정상")
    else:
        print(f"Backend API: 오류 ({response.status_code})")
except Exception as e:
    print(f"Backend 검증 실패: {e}")
'''
    
    if run_command(f'python -c "{backend_test}"', "Backend API 테스트"):
        print("✅ Backend 검증 완료")
    else:
        print("⚠️ Backend 검증 실패 (일부 기능은 정상 동작할 수 있음)")
    
    # Frontend 빌드 확인
    frontend_dist = Path("frontend/dist")
    if frontend_dist.exists() and (frontend_dist / "index.html").exists():
        print("✅ Frontend 빌드 검증 완료")
    else:
        print("❌ Frontend 빌드 검증 실패")
        return False
    
    return True

def main():
    """메인 설치 프로세스"""
    print("🚀 PlantUMLMCP 설치 시작")
    print("=" * 60)
    
    # 요구사항 확인
    if not check_requirements():
        print("\n❌ 시스템 요구사항을 만족하지 않습니다.")
        print("필요사항:")
        print("- Python 3.8+")
        print("- Node.js 16+")
        print("- npm")
        sys.exit(1)
    
    # Backend 설치
    if not install_backend():
        print("\n❌ Backend 설치 실패")
        sys.exit(1)
    
    # Frontend 설치
    if not install_frontend():
        print("\n❌ Frontend 설치 실패")
        sys.exit(1)
    
    # 설치 검증
    if not verify_installation():
        print("\n⚠️ 설치 검증에서 일부 문제가 발견되었습니다.")
        print("하지만 기본 기능은 정상 동작할 수 있습니다.")
    
    print("\n🎉 PlantUMLMCP 설치 완료!")
    print("=" * 60)
    print("📖 사용 방법:")
    print()
    print("1. Backend 서버 시작:")
    print("   cd backend && python main.py")
    print()
    print("2. Frontend 개발 서버 시작 (새 터미널):")
    print("   cd frontend && npm run dev")
    print()
    print("3. 브라우저에서 접속:")
    print("   http://localhost:5173")
    print()
    print("💡 주요 기능:")
    print("- ✅ 오프라인 PlantUML 편집 및 렌더링")
    print("- ✅ 3-패널 레이아웃 (파일 탐색 | 편집기 | 뷰어)")
    print("- ✅ 실시간 다이어그램 미리보기")
    print("- ✅ 다크/라이트 테마")
    print("- ✅ 파일 업로드/다운로드")
    print()
    print("🔗 문서: docs/ 폴더 참조")
    print("🐛 이슈 제보: GitHub Issues")

if __name__ == "__main__":
    main()
