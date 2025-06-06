#!/usr/bin/env python3
"""
다이어그램 내보내기 기능 테스트
"""

import asyncio
import sys
import os
from pathlib import Path

# 백엔드 디렉토리를 Python 경로에 추가
backend_dir = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_dir))

from api.plantuml import export_diagram
from pydantic import BaseModel

class TestRequest(BaseModel):
    code: str
    format: str

async def test_export_functionality():
    """다이어그램 내보내기 기능 테스트"""
    print("=== PlantUML 다이어그램 내보내기 테스트 ===\n")
    
    # 테스트 다이어그램 코드
    test_code = """@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
note left: This is a note
@enduml"""
    
    # 지원되는 형식별 테스트
    formats = ["svg", "png", "txt"]
    
    for format_type in formats:
        print(f"📋 {format_type.upper()} 형식 테스트...")
        
        try:
            request = TestRequest(code=test_code, format=format_type)
            result = await export_diagram(request)
            
            if result.get("success"):
                data_size = len(result.get("data", ""))
                print(f"✅ {format_type.upper()} 내보내기 성공!")
                print(f"   - 데이터 크기: {data_size} bytes")
                print(f"   - MIME 타입: {result.get('mime_type', 'N/A')}")
                
                # SVG인 경우 일부 내용 미리보기
                if format_type == "svg" and data_size > 0:
                    preview = result.get("data", "")[:200]
                    print(f"   - 미리보기: {preview}...")
                    
            else:
                print(f"❌ {format_type.upper()} 내보내기 실패!")
                print(f"   - 오류: {result.get('error', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ {format_type.upper()} 테스트 중 예외 발생: {str(e)}")
        
        print()
    
    print("=== 테스트 완료 ===")

if __name__ == "__main__":
    # 비동기 함수 실행
    asyncio.run(test_export_functionality())
