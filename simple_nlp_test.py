#!/usr/bin/env python3
"""
간단한 자연어 변환 테스트
"""

import sys
from pathlib import Path

# 프로젝트 루트 디렉토리를 sys.path에 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from mcp_server.nlp_processor import NLPPlantUMLConverter

def test_simple():
    """간단한 테스트"""
    print("🧪 간단한 자연어 → PlantUML 변환 테스트")
    print("=" * 60)
    
    converter = NLPPlantUMLConverter()
    
    # 시퀀스 다이어그램 테스트
    test_input = "사용자가 시스템에게 로그인을 요청한다. 시스템이 데이터베이스에게 인증을 요청한다."
    
    print(f"입력: {test_input}")
    result = converter.convert(test_input)
    
    if result["success"]:
        print(f"✅ 변환 성공!")
        print(f"타입: {result['diagram_type']}")
        print(f"신뢰도: {result['confidence'] * 100:.1f}%")
        print(f"요소 수: {result['elements_count']}")
        print(f"관계 수: {result['relationships_count']}")
        print("\nPlantUML 코드:")
        print("-" * 40)
        print(result['plantuml_code'])
        print("-" * 40)
    else:
        print(f"❌ 변환 실패: {result.get('error')}")

if __name__ == "__main__":
    test_simple()
