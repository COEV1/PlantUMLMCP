#!/usr/bin/env python3
"""
오류 처리 기능 간단 테스트
"""

def test_validation_logic():
    """검증 로직 테스트"""
    print("🧪 오류 처리 및 검증 로직 테스트")
    print("=" * 50)
    
    test_cases = [
        {
            "name": "올바른 다이어그램",
            "code": "@startuml\nAlice -> Bob: Hello\n@enduml",
            "should_pass": True
        },
        {
            "name": "@startuml 누락",
            "code": "Alice -> Bob: Hello\n@enduml",
            "should_pass": False,
            "expected_error": "missing_startuml"
        },
        {
            "name": "@enduml 누락", 
            "code": "@startuml\nAlice -> Bob: Hello",
            "should_pass": False,
            "expected_error": "missing_enduml"
        },
        {
            "name": "빈 코드",
            "code": "",
            "should_pass": False,
            "expected_error": "empty_code"
        }
    ]
    
    passed = 0
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n테스트 {i}: {test['name']}")
        result = validate_plantuml_basic(test['code'])
        
        if result['valid'] == test['should_pass']:
            print(f"✅ 통과: {result}")
            passed += 1
        else:
            print(f"❌ 실패: 예상 {test['should_pass']}, 실제 {result['valid']}")
            print(f"   오류: {result.get('errors', [])}")
    
    print(f"\n결과: {passed}/{len(test_cases)} 테스트 통과")
    return passed == len(test_cases)

def validate_plantuml_basic(code):
    """기본 PlantUML 검증 로직"""
    errors = []
    
    if not code.strip():
        errors.append({
            "id": "empty_code",
            "message": "코드가 비어있습니다",
            "severity": "error"
        })
        return {"valid": False, "errors": errors}
    
    has_start = "@startuml" in code.lower()
    has_end = "@enduml" in code.lower()
    
    if not has_start:
        errors.append({
            "id": "missing_startuml",
            "message": "@startuml 태그가 누락되었습니다",
            "severity": "error"
        })
    
    if not has_end:
        errors.append({
            "id": "missing_enduml", 
            "message": "@enduml 태그가 누락되었습니다",
            "severity": "error"
        })
    
    # 추가 검증 로직
    if '"' in code and code.count('"') % 2 != 0:
        errors.append({
            "id": "unclosed_quote",
            "message": "닫히지 않은 따옴표가 있습니다",
            "severity": "warning"
        })
    
    brace_open = code.count('{')
    brace_close = code.count('}')
    if brace_open != brace_close:
        errors.append({
            "id": "brace_mismatch",
            "message": f"중괄호 개수가 맞지 않습니다 ({brace_open}:{brace_close})",
            "severity": "error"
        })
    
    error_count = len([e for e in errors if e['severity'] == 'error'])
    
    return {
        "valid": error_count == 0,
        "errors": errors,
        "syntax_score": max(0, 100 - error_count * 15 - (len(errors) - error_count) * 5)
    }

def test_auto_fix_logic():
    """자동 수정 로직 테스트"""
    print("\n🔧 자동 수정 로직 테스트")
    print("=" * 30)
    
    test_cases = [
        {
            "original": "Alice -> Bob: Hello",
            "expected": "@startuml\nAlice -> Bob: Hello\n@enduml"
        },
        {
            "original": "@startuml\nAlice -> Bob: Hello",  
            "expected": "@startuml\nAlice -> Bob: Hello\n@enduml"
        }
    ]
    
    for i, test in enumerate(test_cases, 1):
        fixed = apply_basic_auto_fix(test['original'])
        print(f"테스트 {i}:")
        print(f"  원본: {repr(test['original'])}")
        print(f"  수정: {repr(fixed)}")
        print(f"  예상: {repr(test['expected'])}")
        print(f"  결과: {'✅' if fixed == test['expected'] else '❌'}")

def apply_basic_auto_fix(code):
    """기본 자동 수정 로직"""
    if not code.strip():
        return "@startuml\n' 여기에 다이어그램을 작성하세요\n@enduml"
    
    fixed = code
    
    # @startuml 추가
    if "@startuml" not in fixed.lower():
        fixed = f"@startuml\n{fixed}"
    
    # @enduml 추가  
    if "@enduml" not in fixed.lower():
        fixed = f"{fixed}\n@enduml"
    
    return fixed

if __name__ == "__main__":
    success1 = test_validation_logic()
    test_auto_fix_logic()
    
    print(f"\n🎯 전체 테스트 결과: {'성공' if success1 else '실패'}")
