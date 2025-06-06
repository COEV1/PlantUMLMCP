#!/usr/bin/env python3
"""
강화된 다이어그램 내보내기 기능 종합 테스트
"""

import requests
import json
import time
import base64
from pathlib import Path

def test_enhanced_export_functionality():
    """강화된 내보내기 기능 종합 테스트"""
    print("🎯 PlantUML 다이어그램 내보내기 기능 종합 테스트")
    print("=" * 60)
    
    base_url = "http://localhost:8000"
    
    # 다양한 테스트 케이스
    test_cases = [
        {
            "name": "기본 시퀀스 다이어그램",
            "code": """@startuml
title Enhanced Export Test
Alice -> Bob: Authentication Request
Bob --> Alice: Authentication Response
Alice -> Bob: Another authentication Request
Alice <-- Bob: Another authentication Response
@enduml""",
            "formats": ["svg", "png", "txt"]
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

class Cat extends Animal {
  +color: String
  +meow(): void
}

Animal <|-- Dog
Animal <|-- Cat
@enduml""",
            "formats": ["svg", "png"]
        },
        {
            "name": "복잡한 액티비티 다이어그램",
            "code": """@startuml
start
:사용자 로그인;
if (로그인 성공?) then (예)
  :대시보드 표시;
  :메뉴 선택;
  if (관리자?) then (예)
    :관리자 기능;
  else (아니오)
    :일반 사용자 기능;
  endif
else (아니오)
  :오류 메시지 표시;
  stop
endif
:로그아웃;
stop
@enduml""",
            "formats": ["svg", "png", "txt"]
        }
    ]
    
    results = {
        "total_tests": 0,
        "successful_exports": 0,
        "failed_exports": 0,
        "format_results": {}
    }
    
    for test_case in test_cases:
        print(f"\n📋 테스트: {test_case['name']}")
        print("-" * 40)
        
        for format_type in test_case['formats']:
            results["total_tests"] += 1
            
            print(f"  🔄 {format_type.upper()} 형식 테스트...")
            
            success = test_single_export(
                base_url, 
                test_case['code'], 
                format_type, 
                f"{test_case['name'].replace(' ', '_')}_{format_type}"
            )
            
            if success:
                results["successful_exports"] += 1
                print(f"  ✅ {format_type.upper()} 성공!")
            else:
                results["failed_exports"] += 1
                print(f"  ❌ {format_type.upper()} 실패!")
            
            # 형식별 통계
            if format_type not in results["format_results"]:
                results["format_results"][format_type] = {"success": 0, "failed": 0}
            
            if success:
                results["format_results"][format_type]["success"] += 1
            else:
                results["format_results"][format_type]["failed"] += 1
    
    # 결과 요약 출력
    print_test_summary(results)
    
    # 추가 기능 테스트
    test_advanced_features(base_url)
    
    return results["failed_exports"] == 0

def test_single_export(base_url, code, format_type, filename):
    """단일 내보내기 테스트"""
    try:
        # API 요청
        response = requests.post(
            f"{base_url}/api/plantuml/export",
            json={"code": code, "format": format_type},
            headers={"Content-Type": "application/json"},
            timeout=15
        )
        
        if response.status_code != 200:
            print(f"    ❌ HTTP 오류: {response.status_code}")
            return False
        
        result = response.json()
        
        if not result.get("success"):
            print(f"    ❌ API 오류: {result.get('error', 'Unknown error')}")
            return False
        
        # 데이터 유효성 검증
        data = result.get("data")
        if not data:
            print(f"    ❌ 빈 데이터")
            return False
        
        # 파일 크기 검증
        size = result.get("size", 0)
        if size < 100:  # 최소 크기 검증
            print(f"    ⚠️  파일 크기가 작습니다: {size} bytes")
        
        # 파일 저장
        save_success = save_exported_data(data, f"{filename}.{format_type}", format_type)
        
        if save_success:
            print(f"    💾 파일 저장: {size} bytes")
            return True
        else:
            print(f"    ❌ 파일 저장 실패")
            return False
        
    except requests.Timeout:
        print(f"    ❌ 타임아웃")
        return False
    except Exception as e:
        print(f"    ❌ 예외: {str(e)}")
        return False

def save_exported_data(data, filename, format_type):
    """내보낸 데이터 저장"""
    try:
        output_dir = Path(__file__).parent / "test_output" / "enhanced_export"
        output_dir.mkdir(parents=True, exist_ok=True)
        
        file_path = output_dir / filename
        
        if format_type == "png":
            # PNG는 base64 디코딩
            with open(file_path, "wb") as f:
                f.write(base64.b64decode(data))
        else:
            # SVG, TXT는 텍스트 저장
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(data)
        
        return True
        
    except Exception as e:
        print(f"    ❌ 저장 오류: {str(e)}")
        return False

def test_advanced_features(base_url):
    """고급 기능 테스트"""
    print(f"\n🔧 고급 기능 테스트")
    print("-" * 30)
    
    # 1. 오류 패턴 API 테스트
    print("  📋 오류 패턴 API 테스트...")
    try:
        response = requests.get(f"{base_url}/api/plantuml/error-patterns")
        if response.status_code == 200:
            patterns = response.json()
            print(f"  ✅ {len(patterns.get('common_errors', []))}개 오류 패턴 로드")
        else:
            print(f"  ❌ 오류 패턴 API 실패: {response.status_code}")
    except Exception as e:
        print(f"  ❌ 오류 패턴 테스트 실패: {str(e)}")
    
    # 2. 지원 형식 API 테스트
    print("  📋 지원 형식 API 테스트...")
    try:
        response = requests.get(f"{base_url}/api/plantuml/formats")
        if response.status_code == 200:
            formats = response.json()
            print(f"  ✅ {len(formats.get('formats', []))}개 형식 지원")
        else:
            print(f"  ❌ 형식 API 실패: {response.status_code}")
    except Exception as e:
        print(f"  ❌ 형식 테스트 실패: {str(e)}")
    
    # 3. 잘못된 형식 테스트
    print("  📋 잘못된 형식 처리 테스트...")
    try:
        response = requests.post(
            f"{base_url}/api/plantuml/export",
            json={"code": "@startuml\nA -> B\n@enduml", "format": "invalid"},
            headers={"Content-Type": "application/json"}
        )
        if response.status_code == 400:
            print(f"  ✅ 잘못된 형식 올바르게 거부")
        else:
            print(f"  ❌ 잘못된 형식 처리 미흡: {response.status_code}")
    except Exception as e:
        print(f"  ❌ 잘못된 형식 테스트 실패: {str(e)}")

def print_test_summary(results):
    """테스트 결과 요약 출력"""
    print("\n" + "=" * 60)
    print("📊 테스트 결과 요약")
    print("=" * 60)
    
    total = results["total_tests"]
    success = results["successful_exports"]
    failed = results["failed_exports"]
    success_rate = (success / total * 100) if total > 0 else 0
    
    print(f"전체 테스트: {total}개")
    print(f"성공: {success}개")
    print(f"실패: {failed}개")
    print(f"성공률: {success_rate:.1f}%")
    
    print("\n📋 형식별 결과:")
    for format_type, stats in results["format_results"].items():
        format_total = stats["success"] + stats["failed"]
        format_rate = (stats["success"] / format_total * 100) if format_total > 0 else 0
        print(f"  {format_type.upper()}: {stats['success']}/{format_total} ({format_rate:.1f}%)")
    
    if failed == 0:
        print("\n🎉 모든 테스트 통과!")
    else:
        print(f"\n⚠️  {failed}개 테스트 실패")

if __name__ == "__main__":
    success = test_enhanced_export_functionality()
    exit(0 if success else 1)
