#!/usr/bin/env python3
"""
PlantUML 다이어그램 내보내기 통합 테스트
"""

import requests
import json
import time
from pathlib import Path

def test_backend_export_api():
    """백엔드 내보내기 API 테스트"""
    print("=== 백엔드 내보내기 API 통합 테스트 ===\n")
    
    base_url = "http://localhost:8000"
    test_code = """@startuml
title Export Test Diagram
Alice -> Bob: Hello
Bob -> Alice: Hi there!
note left: This is a test
@enduml"""
    
    formats = ["svg", "png", "txt"]
    
    for format_type in formats:
        print(f"📋 {format_type.upper()} 형식 API 테스트...")
        
        try:
            # API 요청
            response = requests.post(
                f"{base_url}/api/plantuml/export",
                json={"code": test_code, "format": format_type},
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                
                if result.get("success"):
                    print(f"✅ {format_type.upper()} API 호출 성공!")
                    print(f"   - 상태: {response.status_code}")
                    print(f"   - 데이터 크기: {result.get('size', 0)} bytes")
                    print(f"   - MIME 타입: {result.get('mime_type', 'N/A')}")
                    
                    # 파일로 저장 테스트
                    save_exported_file(result.get("data"), f"test_export.{format_type}", format_type)
                    
                else:
                    print(f"❌ {format_type.upper()} 내보내기 실패!")
                    print(f"   - 오류: {result.get('error', 'Unknown error')}")
            else:
                print(f"❌ HTTP 오류: {response.status_code}")
                print(f"   - 응답: {response.text}")
                
        except Exception as e:
            print(f"❌ {format_type.upper()} 테스트 중 예외: {str(e)}")
        
        print()
    
    print("=== 통합 테스트 완료 ===")

def save_exported_file(data, filename, format_type):
    """내보낸 데이터를 파일로 저장"""
    try:
        output_dir = Path(__file__).parent / "test_output"
        output_dir.mkdir(exist_ok=True)
        
        file_path = output_dir / filename
        
        if format_type == "png":
            # PNG는 base64 디코딩 필요
            import base64
            with open(file_path, "wb") as f:
                f.write(base64.b64decode(data))
        else:
            # SVG, TXT는 텍스트로 저장
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(data)
        
        print(f"   - 파일 저장 완료: {file_path}")
        
    except Exception as e:
        print(f"   - 파일 저장 실패: {str(e)}")

if __name__ == "__main__":
    test_backend_export_api()
