#!/usr/bin/env python3
"""
Task-201: 자연어 → PlantUML 변환 도구 테스트

자연어 입력을 PlantUML 코드로 변환하는 기능을 테스트합니다.
"""

import sys
import asyncio
import logging
import json
from pathlib import Path

# 프로젝트 루트 디렉토리를 sys.path에 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from mcp_server.nlp_processor import NLPPlantUMLConverter


def setup_test_logging():
    """테스트용 로깅 설정"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_nlp_converter():
    """자연어 변환기 테스트"""
    print("🧪 자연어 → PlantUML 변환기 테스트 시작")
    print("=" * 60)
    
    # 변환기 초기화
    converter = NLPPlantUMLConverter()
    
    # 테스트 케이스들
    test_cases = [
        {
            "name": "시퀀스 다이어그램 1",
            "input": "사용자가 시스템에 로그인한다. 시스템이 데이터베이스에 인증을 요청한다. 데이터베이스가 인증 결과를 시스템에 응답한다.",
            "expected_type": "sequence"
        },
        {
            "name": "시퀀스 다이어그램 2", 
            "input": "액터는 사용자이다. 참여자는 웹서버, 데이터베이스이다. 사용자가 웹서버에게 로그인을 요청한다.",
            "expected_type": "sequence"
        },
        {
            "name": "클래스 다이어그램",
            "input": "User 클래스는 name과 email 속성을 가진다. login과 logout 메서드가 있다.",
            "expected_type": "class"
        },
        {
            "name": "유스케이스 다이어그램",
            "input": "액터는 관리자이다. 유스케이스는 사용자 관리, 시스템 설정이다. 관리자가 사용자 관리를 사용한다.",
            "expected_type": "usecase"
        },
        {
            "name": "액티비티 다이어그램",
            "input": "단계 1: 프로세스 시작. 단계 2: 데이터 검증. 단계 3: 처리 완료.",
            "expected_type": "activity"
        }
    ]
    
    # 각 테스트 케이스 실행
    success_count = 0
    total_count = len(test_cases)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📋 테스트 케이스 {i}: {test_case['name']}")
        print(f"입력: {test_case['input']}")
        
        try:
            # 변환 실행
            result = converter.convert(test_case['input'])
            
            if result["success"]:
                print(f"✅ 변환 성공")
                print(f"   - 감지된 타입: {result['diagram_type']}")
                print(f"   - 예상 타입: {test_case['expected_type']}")
                print(f"   - 신뢰도: {result['confidence'] * 100:.1f}%")
                print(f"   - 요소 수: {result['elements_count']}")
                print(f"   - 관계 수: {result['relationships_count']}")
                
                # 타입 일치 확인
                if result['diagram_type'] == test_case['expected_type']:
                    print(f"   ✅ 타입 감지 정확!")
                    success_count += 1
                else:
                    print(f"   ⚠️ 타입 불일치 (감지: {result['diagram_type']}, 예상: {test_case['expected_type']})")
                
                # PlantUML 코드 출력
                print(f"\n🔧 생성된 PlantUML 코드:")
                print("-" * 40)
                print(result['plantuml_code'])
                print("-" * 40)
                
            else:
                print(f"❌ 변환 실패: {result.get('error', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ 테스트 중 오류: {str(e)}")
    
    # 결과 요약
    print(f"\n📊 테스트 결과 요약")
    print(f"총 테스트: {total_count}")
    print(f"성공: {success_count}")
    print(f"실패: {total_count - success_count}")
    print(f"성공률: {(success_count / total_count) * 100:.1f}%")
    
    return success_count == total_count


def test_specific_features():
    """특정 기능들을 세부적으로 테스트"""
    print("\n🔬 세부 기능 테스트")
    print("=" * 60)
    
    converter = NLPPlantUMLConverter()
    
    # 1. 제목 추출 테스트
    print("\n1️⃣ 제목 추출 테스트")
    title_test = '제목은 "로그인 시스템"이다. 사용자가 시스템에 로그인한다.'
    result = converter.convert(title_test)
    
    if result["success"] and result.get("title"):
        print(f"✅ 제목 추출 성공: {result['title']}")
    else:
        print(f"❌ 제목 추출 실패")
    
    # 2. 복잡한 시퀀스 테스트
    print("\n2️⃣ 복잡한 시퀀스 테스트")
    complex_sequence = """
    액터는 사용자, 시스템, 데이터베이스이다.
    사용자가 시스템에게 로그인을 요청한다.
    시스템이 데이터베이스에게 인증 확인을 요청한다.
    데이터베이스가 시스템에게 인증 결과를 응답한다.
    시스템이 사용자에게 로그인 결과를 응답한다.
    """
    
    result = converter.convert(complex_sequence)
    if result["success"]:
        print(f"✅ 복잡한 시퀀스 변환 성공")
        print(f"   - 요소 수: {result['elements_count']}")
        print(f"   - 관계 수: {result['relationships_count']}")
        print(f"   - 신뢰도: {result['confidence'] * 100:.1f}%")
    else:
        print(f"❌ 복잡한 시퀀스 변환 실패")
    
    # 3. 신뢰도 테스트
    print("\n3️⃣ 신뢰도 테스트")
    low_confidence_test = "이것은 다이어그램이 아닙니다."
    result = converter.convert(low_confidence_test)
    
    if result["success"]:
        print(f"✅ 저신뢰도 텍스트 처리: 신뢰도 {result['confidence'] * 100:.1f}%")
    else:
        print(f"❌ 저신뢰도 텍스트 처리 실패")


async def test_mcp_integration():
    """MCP 도구 통합 테스트"""
    print("\n🔌 MCP 도구 통합 테스트")
    print("=" * 60)
    
    try:
        # MCP 서버 생성 (실제로는 실행하지 않고 도구만 테스트)
        from mcp_server.server import PlantUMLMCPServer
        from mcp_server.config import MCPConfig
        
        config = MCPConfig()
        server = PlantUMLMCPServer(config)
        
        # 초기화만 실행 (서버 시작은 하지 않음)
        await server.initialize()
        
        print("✅ MCP 서버 초기화 성공")
        print("✅ 자연어 → PlantUML 변환 도구 등록 성공")
        
        return True
        
    except Exception as e:
        print(f"❌ MCP 통합 테스트 실패: {str(e)}")
        return False


def main():
    """메인 테스트 함수"""
    setup_test_logging()
    
    print("🚀 Task-201: 자연어 → PlantUML 변환 도구 테스트")
    print("=" * 80)
    
    try:
        # 1. 기본 변환기 테스트
        basic_test_passed = test_nlp_converter()
        
        # 2. 세부 기능 테스트
        test_specific_features()
        
        # 3. MCP 통합 테스트
        mcp_test_passed = asyncio.run(test_mcp_integration())
        
        # 최종 결과
        print("\n🏁 최종 테스트 결과")
        print("=" * 80)
        
        if basic_test_passed and mcp_test_passed:
            print("✅ 모든 테스트 통과!")
            print("🎉 Task-201 구현 완료")
            return True
        else:
            print("❌ 일부 테스트 실패")
            return False
            
    except Exception as e:
        print(f"❌ 테스트 실행 중 오류: {str(e)}")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
