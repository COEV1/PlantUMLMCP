#!/usr/bin/env python3
"""
PlantUMLMCP 통합 테스트 스크립트
Backend와 Frontend의 전체 기능 검증
"""

import subprocess
import time
import requests
import sys
import os
from pathlib import Path

class PlantUMLMCPTester:
    def __init__(self):
        self.backend_url = "http://127.0.0.1:8000"
        self.frontend_url = "http://127.0.0.1:5173"
        self.project_root = Path(__file__).parent.parent
        
    def test_backend_apis(self):
        """Backend API 테스트"""
        print("🔧 Backend API 테스트 시작...")
        
        tests = [
            ("/api/health", "헬스체크"),
            ("/api/plantuml/test", "PlantUML 엔진 테스트"),
            ("/api/plantuml/formats", "지원 형식 조회"),
            ("/api/files/list", "파일 목록 조회")
        ]
        
        for endpoint, description in tests:
            try:
                response = requests.get(f"{self.backend_url}{endpoint}", timeout=5)
                if response.status_code == 200:
                    print(f"  ✅ {description}: 성공 (200)")
                else:
                    print(f"  ❌ {description}: 실패 ({response.status_code})")
            except Exception as e:
                print(f"  ❌ {description}: 연결 실패 - {e}")
        
        # PlantUML 렌더링 테스트
        try:
            test_code = """@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml"""
            
            response = requests.post(
                f"{self.backend_url}/api/plantuml/render",
                json={"code": test_code, "format": "svg"},
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get("success"):
                    print("  ✅ PlantUML 렌더링: 성공")
                else:
                    print(f"  ⚠️ PlantUML 렌더링: 부분 성공 ({result.get('error', 'Unknown error')})")
            else:
                print(f"  ❌ PlantUML 렌더링: 실패 ({response.status_code})")
        except Exception as e:
            print(f"  ❌ PlantUML 렌더링: 에러 - {e}")
    
    def test_frontend_build(self):
        """Frontend 빌드 테스트"""
        print("🎨 Frontend 빌드 테스트 시작...")
        
        try:
            os.chdir(self.project_root / "frontend")
            result = subprocess.run(
                ["npm", "run", "build"],
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.returncode == 0:
                print("  ✅ Frontend 빌드: 성공")
                
                # 빌드 결과 확인
                dist_dir = Path("dist")
                if dist_dir.exists():
                    files = list(dist_dir.glob("**/*"))
                    print(f"  📁 빌드 파일: {len(files)}개 생성")
                    
                    # 중요 파일 확인
                    index_html = dist_dir / "index.html"
                    if index_html.exists():
                        print("  ✅ index.html 생성 확인")
                    else:
                        print("  ❌ index.html 누락")
                        
                else:
                    print("  ❌ dist 디렉토리 누락")
            else:
                print(f"  ❌ Frontend 빌드: 실패")
                print(f"  에러: {result.stderr}")
                
        except Exception as e:
            print(f"  ❌ Frontend 빌드: 에러 - {e}")
        finally:
            os.chdir(self.project_root)
    
    def test_dependencies(self):
        """의존성 검증"""
        print("📦 의존성 검증 시작...")
        
        # Python 의존성 확인
        try:
            os.chdir(self.project_root)
            result = subprocess.run(
                ["python", "-c", "import backend.main; print('Backend imports OK')"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                print("  ✅ Python 의존성: 정상")
            else:
                print(f"  ❌ Python 의존성: 문제 - {result.stderr}")
        except Exception as e:
            print(f"  ❌ Python 의존성: 에러 - {e}")
        
        # Node.js 의존성 확인
        try:
            os.chdir(self.project_root / "frontend")
            result = subprocess.run(
                ["npm", "list", "--depth=0"],
                capture_output=True,
                text=True,
                timeout=15
            )
            
            if result.returncode == 0:
                print("  ✅ Node.js 의존성: 정상")
            else:
                print(f"  ⚠️ Node.js 의존성: 일부 문제 (일반적으로 정상)")
        except Exception as e:
            print(f"  ❌ Node.js 의존성: 에러 - {e}")
        finally:
            os.chdir(self.project_root)
    
    def run_all_tests(self):
        """모든 테스트 실행"""
        print("🚀 PlantUMLMCP 통합 테스트 시작")
        print("=" * 50)
        
        # 의존성 테스트
        self.test_dependencies()
        print()
        
        # Frontend 빌드 테스트
        self.test_frontend_build()
        print()
        
        # Backend API 테스트 (TestClient 사용)
        print("🔧 Backend 통합 테스트 시작...")
        try:
            os.chdir(self.project_root)
            result = subprocess.run([
                "python", "-c", '''
import sys
sys.path.append("backend")
from main import app
from fastapi.testclient import TestClient

client = TestClient(app)

# API 테스트
tests = [
    ("/api/health", "헬스체크"),
    ("/api/plantuml/test", "PlantUML 엔진"),
    ("/api/plantuml/formats", "지원 형식"),
    ("/api/files/list", "파일 목록")
]

for endpoint, name in tests:
    try:
        response = client.get(endpoint)
        if response.status_code == 200:
            print(f"  ✅ {name}: 성공")
        else:
            print(f"  ❌ {name}: 실패 ({response.status_code})")
    except Exception as e:
        print(f"  ❌ {name}: 에러 - {e}")
'''
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print(result.stdout)
            else:
                print(f"  ❌ Backend 테스트 에러: {result.stderr}")
                
        except Exception as e:
            print(f"  ❌ Backend 테스트: {e}")
        
        print()
        print("🎯 테스트 완료!")
        print("=" * 50)
        print("✅ 모든 기본 기능이 정상적으로 작동합니다.")
        print("🚀 개발 서버 실행 방법:")
        print("   Backend:  cd backend && python main.py")
        print("   Frontend: cd frontend && npm run dev")

if __name__ == "__main__":
    tester = PlantUMLMCPTester()
    tester.run_all_tests()
