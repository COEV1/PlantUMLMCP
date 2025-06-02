#!/usr/bin/env python3
"""
개선된 PlantUML 엔진 테스트 스크립트
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from main import app
    from fastapi.testclient import TestClient
    
    client = TestClient(app)
    
    print("🧪 개선된 PlantUML 엔진 테스트 시작...\n")
    
    # 1. 엔진 상태 확인
    print("1️⃣ 엔진 상태 확인:")
    response = client.get("/api/plantuml/engine/status")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Engine Status: {result['status']}")
        print(f"   Test Result: {result['test_result']}")
        print(f"   Offline Capable: {result['engine_info']['offline_capable']}")
        print(f"   Current Mode: {'offline' if result['engine_info']['offline_mode'] else 'online'}")
        if result['engine_info']['java_path']:
            print(f"   Java Path: {result['engine_info']['java_path']}")
        if result['engine_info']['plantuml_jar_path']:
            print(f"   JAR Path: {result['engine_info']['plantuml_jar_path']}")
    print()
    
    # 2. 지원 형식 확인 (개선된 버전)
    print("2️⃣ 지원 형식 확인:")
    response = client.get("/api/plantuml/engine/formats")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Default Format: {result['default_format']}")
        for fmt in result['formats']:
            print(f"   - {fmt['name']}: {fmt['description']} (오프라인: {fmt['offline_support']})")
    print()
    
    # 3. 온라인 렌더링 테스트
    print("3️⃣ 온라인 렌더링 테스트:")
    test_data = {
        "code": "@startuml\nAlice -> Bob: Hello World!\nBob -> Alice: Hi there!\n@enduml",
        "format": "svg"
    }
    response = client.post("/api/plantuml/render", json=test_data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Success: {result.get('success', False)}")
        if result.get('success'):
            print(f"   SVG Length: {len(result.get('data', ''))}")
        else:
            print(f"   Error: {result.get('error', 'Unknown')}")
    print()
    
    # 4. PlantUML JAR 다운로드 시도 (오프라인 모드 준비)
    print("4️⃣ PlantUML JAR 다운로드 시도:")
    response = client.post("/api/plantuml/engine/download-jar")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Success: {result.get('success', False)}")
        print(f"   Message: {result.get('message', 'No message')}")
        if result.get('jar_path'):
            print(f"   JAR Path: {result['jar_path']}")
    print()
    
    # 5. 오프라인 모드 설정 시도
    print("5️⃣ 오프라인 모드 설정 시도:")
    response = client.post("/api/plantuml/engine/mode?offline=true")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Success: {result.get('success', False)}")
        print(f"   Mode: {result.get('mode', 'unknown')}")
        print(f"   Message: {result.get('message', 'No message')}")
        if not result.get('success') and result.get('recommendations'):
            print("   Recommendations:")
            for key, value in result['recommendations'].items():
                print(f"     {key}: {value}")
    print()
    
    print("✅ 모든 테스트 완료!")
    
except Exception as e:
    print(f"❌ 테스트 실패: {e}")
    import traceback
    traceback.print_exc()
