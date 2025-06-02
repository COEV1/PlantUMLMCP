#!/usr/bin/env python3
"""
FastAPI 서버 테스트 스크립트
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from main import app
    from fastapi.testclient import TestClient
    
    client = TestClient(app)
    
    print("🧪 FastAPI 서버 테스트 시작...\n")
    
    # 1. 루트 엔드포인트 테스트
    print("1️⃣ 루트 엔드포인트 테스트:")
    response = client.get("/")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    print()
    
    # 2. 헬스체크 테스트
    print("2️⃣ 헬스체크 엔드포인트 테스트:")
    response = client.get("/api/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    print()
    
    # 3. PlantUML 테스트 엔드포인트
    print("3️⃣ PlantUML 테스트 엔드포인트:")
    response = client.get("/api/plantuml/test")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    print()
    
    # 4. PlantUML 렌더링 테스트
    print("4️⃣ PlantUML 렌더링 테스트:")
    test_data = {
        "code": "@startuml\nAlice -> Bob: Hello World!\n@enduml",
        "format": "svg"
    }
    response = client.post("/api/plantuml/render", json=test_data)
    print(f"   Status: {response.status_code}")
    result = response.json()
    print(f"   Success: {result.get('success', False)}")
    print(f"   Format: {result.get('format', 'unknown')}")
    if result.get('error'):
        print(f"   Error: {result['error']}")
    else:
        print(f"   Data length: {len(result.get('data', ''))}")
    print()
    
    # 5. 파일 목록 테스트
    print("5️⃣ 파일 목록 엔드포인트 테스트:")
    response = client.get("/api/files/list")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    print()
    
    print("✅ 모든 테스트 완료!")
    
except Exception as e:
    print(f"❌ 테스트 실패: {e}")
    import traceback
    traceback.print_exc()
