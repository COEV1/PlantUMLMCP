#!/usr/bin/env python3
"""
강화된 오류 처리 및 검증 기능 테스트
"""

import asyncio
import sys
import os
import json
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from backend.services.enhanced_plantuml_service import EnhancedPlantUMLService

async def test_enhanced_validation():
    """강화된 검증 기능 테스트"""
    service = EnhancedPlantUMLService()
    
    test_cases = [
        {
            "name": "올바른 다이어그램",
            "code": """@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml""",
            "expected_valid": True
        },
        {
            "name": "@startuml 누락",
            "code": """Alice -> Bob: Hello World!
@enduml""",
            "expected_valid": False,
            "expected_errors": ["missing_startuml"]
        },
        {
            "name": "@enduml 누락",
            "code": """@startuml
Alice -> Bob: Hello World!""",
            "expected_valid": False,
            "expected_errors": ["missing_enduml"]
        },
        {
            "name": "잘못된 화살표",
            "code": """@startuml
Alice < - > Bob: Invalid arrow
@enduml""",
            "expected_valid": True,  # 경고만 발생
            "expected_warnings": ["invalid_arrow"]
        },
        {
            "name": "중괄호 불일치",
            "code": """@startuml
class Test {
  method()
@enduml""",
            "expected_valid": False,
            "expected_errors": ["brace_mismatch"]
        },
        {
            "name": "닫히지 않은 문자열",
            "code": """@startuml
Alice -> Bob: "Hello World
@enduml""",
            "expected_valid": True,  # 경고만 발생
            "expected_warnings": ["unclosed_quote"]
        },
        {
            "name": "빈 코드",
            "code": "",
            "expected_valid": False,
            "expected_errors": ["empty_code"]
        },
        {
            "name": "클래스 다이어그램",
            "code": """@startuml
class Animal {
  +name: String
  +age: Integer
  +makeSound(): void
}

class Dog extends Animal {
  +breed: String
  +bark(): void
}

Animal <|-- Dog
@enduml""",
            "expected_valid": True,
            "expected_diagram_type": "class"
        },
        {
            "name": "시퀀스 다이어그램",
            "code": """@startuml
participant User
participant System
participant Database

User -> System: Login Request
activate System
System -> Database: Validate User
activate Database
Database -> System: User Valid
deactivate Database
System -> User: Login Success
deactivate System
@enduml""",
            "expected_valid": True,
            "expected_diagram_type": "sequence"
        }
    ]
    
    print("🧪 강화된 PlantUML 검증 기능 테스트")
    print("=" * 50)
    
    passed = 0
    failed = 0
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n테스트 {i}: {test_case['name']}")
        print("-" * 30)
        
        try:
            is_valid, validation_data = await service.validate_enhanced(test_case['code'])
            
            # 기본 유효성 검증
            if is_valid == test_case['expected_valid']:
                print(f"✅ 유효성 검증: {is_valid}")
            else:
                print(f"❌ 유효성 검증 실패: 예상 {test_case['expected_valid']}, 실제 {is_valid}")
                failed += 1
                continue
            
            # 오류 검증
            if 'expected_errors' in test_case:
                errors = validation_data.get('errors', [])
                error_types = [err.get('type', err.get('id', '')) for err in errors]
                
                for expected_error in test_case['expected_errors']:
                    if any(expected_error in error_type for error_type in error_types):
                        print(f"✅ 예상 오류 발견: {expected_error}")
                    else:
                        print(f"❌ 예상 오류 없음: {expected_error}")
                        print(f"   실제 오류: {error_types}")
                        failed += 1
                        continue
            
            # 경고 검증
            if 'expected_warnings' in test_case:
                warnings = validation_data.get('warnings', [])
                warning_types = [warn.get('type', warn.get('id', '')) for warn in warnings]
                
                for expected_warning in test_case['expected_warnings']:
                    if any(expected_warning in warning_type for warning_type in warning_types):
                        print(f"✅ 예상 경고 발견: {expected_warning}")
                    else:
                        print(f"❌ 예상 경고 없음: {expected_warning}")
                        print(f"   실제 경고: {warning_types}")
                        failed += 1
                        continue
            
            # 다이어그램 타입 검증
            if 'expected_diagram_type' in test_case:
                diagram_type = validation_data.get('diagram_type', 'unknown')
                if diagram_type == test_case['expected_diagram_type']:
                    print(f"✅ 다이어그램 타입: {diagram_type}")
                else:
                    print(f"❌ 다이어그램 타입 불일치: 예상 {test_case['expected_diagram_type']}, 실제 {diagram_type}")
                    failed += 1
                    continue
            
            # 추가 정보 출력
            if validation_data:
                score = validation_data.get('syntax_score', 0)
                suggestions = validation_data.get('suggestions', [])
                auto_fix = validation_data.get('auto_fix_available', False)
                
                print(f"📊 문법 점수: {score}/100")
                print(f"💡 제안사항: {len(suggestions)}개")
                print(f"🔧 자동수정: {'가능' if auto_fix else '불가능'}")
                
                if suggestions:
                    for suggestion in suggestions[:2]:  # 첫 2개만 표시
                        print(f"   💭 {suggestion.get('message', '')}")
            
            passed += 1
            
        except Exception as e:
            print(f"❌ 테스트 실행 중 오류: {str(e)}")
            failed += 1
    
    print("\n" + "=" * 50)
    print(f"📈 테스트 결과: {passed}개 성공, {failed}개 실패")
    print(f"📊 성공률: {passed/(passed+failed)*100:.1f}%")
    
    return failed == 0

async def test_auto_fix_functionality():
    """자동 수정 기능 테스트"""
    service = EnhancedPlantUMLService()
    
    print("\n🔧 자동 수정 기능 테스트")
    print("=" * 50)
    
    test_cases = [
        {
            "name": "태그 누락 수정",
            "original": "Alice -> Bob: Hello",
            "should_fix": True
        },
        {
            "name": "화살표 수정",
            "original": "@startuml\nAlice < - > Bob: Hello\n@enduml",
            "should_fix": True
        }
    ]
    
    for test_case in test_cases:
        print(f"\n테스트: {test_case['name']}")
        print(f"원본: {test_case['original']}")
        
        # 검증 실행
        is_valid, validation_data = await service.validate_enhanced(test_case['original'])
        
        if validation_data.get('auto_fix_available'):
            print("✅ 자동 수정 가능")
            
            # 자동 수정 적용 (실제 구현에서는 별도 메서드)
            auto_fixes = []
            for error in validation_data.get('errors', []):
                if error.get('auto_fix', {}).get('available'):
                    auto_fixes.append(error['auto_fix']['code'])
            
            for warning in validation_data.get('warnings', []):
                if warning.get('auto_fix', {}).get('available'):
                    auto_fixes.append(warning['auto_fix']['code'])
            
            if auto_fixes:
                print(f"🔧 수정된 코드: {auto_fixes[0]}")
        else:
            print("❌ 자동 수정 불가능")

if __name__ == "__main__":
    asyncio.run(test_enhanced_validation())
    asyncio.run(test_auto_fix_functionality())
