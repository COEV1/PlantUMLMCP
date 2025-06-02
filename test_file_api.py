#!/usr/bin/env python3
"""
확장된 파일 API 테스트 스크립트
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from main import app
    from fastapi.testclient import TestClient
    import io
    
    client = TestClient(app)
    
    print("🧪 확장된 파일 API 테스트 시작...\n")
    
    # 1. 예제 파일 생성
    print("1️⃣ 예제 파일 생성:")
    response = client.post("/api/files/create-examples")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Message: {result['message']}")
        print(f"   Total Examples: {result['total_examples']}")
        if result['example_files']:
            print("   Created Files:")
            for file_info in result['example_files'][:3]:  # 처음 3개만 표시
                print(f"     - {file_info['name']} ({file_info['size']} bytes)")
    print()
    
    # 2. PlantUML 요약 정보
    print("2️⃣ PlantUML 파일 요약:")
    response = client.get("/api/files/plantuml-summary")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        summary = result['summary']
        print(f"   Total PlantUML Files: {summary['total_plantuml_files']}")
        print(f"   Total Size: {summary['total_plantuml_size_kb']} KB")
        print("   Diagram Types:")
        for dtype, count in summary['diagram_types'].items():
            if count > 0:
                print(f"     - {dtype}: {count}")
    print()
    
    # 3. 파일 통계
    print("3️⃣ 파일 통계:")
    response = client.get("/api/files/statistics")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Total Files: {result['total_files']}")
        print(f"   Total Size: {result['total_size_mb']} MB")
        print(f"   Max File Size: {result['max_file_size_mb']} MB")
        print("   Extensions:")
        for ext, count in result['extensions'].items():
            print(f"     - {ext}: {count} files")
    print()
    
    # 4. 파일 내용 조회 (예제 파일)
    print("4️⃣ 파일 내용 조회 (sequence_diagram.puml):")
    response = client.get("/api/files/content/sequence_diagram.puml")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Filename: {result['filename']}")
        print(f"   Size: {result['size']} chars")
        print(f"   Lines: {result['lines']}")
        print(f"   Content Preview: {result['content'][:100]}...")
    print()
    
    # 5. 파일 검증
    print("5️⃣ 파일 PlantUML 문법 검증:")
    response = client.post("/api/files/validate/sequence_diagram.puml")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        validation = result['validation']
        print(f"   Filename: {result['filename']}")
        print(f"   Is Valid: {validation['is_valid']}")
        if not validation['is_valid']:
            print(f"   Error: {validation['error']}")
        print(f"   Content Length: {validation['content_length']}")
    print()
    
    # 6. 파일 렌더링
    print("6️⃣ 파일 렌더링 (sequence_diagram.puml):")
    response = client.post("/api/files/render-file/sequence_diagram.puml?format=svg")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Filename: {result['filename']}")
        print(f"   Format: {result['format']}")
        print(f"   Render Success: {result['render_success']}")
        if result['render_success']:
            print(f"   SVG Size: {result['size']} chars")
        else:
            print(f"   Error: {result['error']}")
    print()
    
    # 7. 파일 백업
    print("7️⃣ 파일 백업 생성:")
    response = client.post("/api/files/backup/sequence_diagram.puml")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Message: {result['message']}")
        print(f"   Original: {result['original_file']}")
        print(f"   Backup: {result['backup_file']}")
    print()
    
    # 8. 간단한 파일 업로드 테스트
    print("8️⃣ 파일 업로드 테스트:")
    test_content = """@startuml
title Test Diagram
A -> B: Hello
B -> A: Hi
@enduml"""
    
    test_file = io.BytesIO(test_content.encode('utf-8'))
    response = client.post(
        "/api/files/upload-with-validation",
        files={"file": ("test.puml", test_file, "text/plain")}
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Message: {result['message']}")
        print(f"   Filename: {result['filename']}")
        validation = result['validation']
        print(f"   Valid: {validation['is_valid']}")
        if result.get('preview'):
            print(f"   Preview Render: {result['preview']['render_success']}")
    print()
    
    print("✅ 모든 테스트 완료!")
    
except Exception as e:
    print(f"❌ 테스트 실패: {e}")
    import traceback
    traceback.print_exc()
