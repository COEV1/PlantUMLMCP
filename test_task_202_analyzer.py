#!/usr/bin/env python3
"""
Task-202: PlantUML 코드 분석 및 설명 도구 테스트

기존 PlantUML 코드를 분석하여 자연어 설명과 개선 제안을 생성하는 기능을 테스트합니다.
"""

import sys
import logging
from pathlib import Path

# 프로젝트 루트 디렉토리를 sys.path에 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from mcp_server.plantuml_analyzer import PlantUMLAnalyzer


def setup_test_logging():
    """테스트용 로깅 설정"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_plantuml_analyzer():
    """PlantUML 분석기 테스트"""
    print("🧪 PlantUML 코드 분석 도구 테스트 시작")
    print("=" * 60)
    
    # 분석기 초기화
    analyzer = PlantUMLAnalyzer()
    
    # 테스트 케이스들
    test_cases = [
        {
            "name": "시퀀스 다이어그램",
            "code": """@startuml
title 로그인 시스템

participant "사용자" as user
participant "웹서버" as web
participant "데이터베이스" as db

user -> web: 로그인 요청
web -> db: 인증 확인
db -> web: 인증 결과
web -> user: 로그인 응답

@enduml"""
        },
        {
            "name": "클래스 다이어그램",
            "code": """@startuml
class User {
    - name: String
    - email: String
    + login()
    + logout()
}

class Admin {
    - permissions: List
    + manageUsers()
}

User <|-- Admin

@enduml"""
        },
        {
            "name": "유스케이스 다이어그램",
            "code": """@startuml
title 온라인 쇼핑 시스템

actor "고객" as customer
actor "관리자" as admin

usecase "상품 검색" as search
usecase "주문 관리" as order
usecase "재고 관리" as inventory

customer --> search
customer --> order
admin --> inventory

@enduml"""
        },
        {
            "name": "오류가 있는 코드",
            "code": """
participant User
User -> System: 메시지
// @enduml이 없음
"""
        }
    ]
    
    # 각 테스트 케이스 실행
    success_count = 0
    total_count = len(test_cases)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📋 테스트 케이스 {i}: {test_case['name']}")
        print(f"코드 길이: {len(test_case['code'])}자")
        
        try:
            # 분석 실행
            result = analyzer.analyze(test_case['code'])
            
            if result["success"]:
                print(f"✅ 분석 성공")
                print(f"   - 다이어그램 타입: {result['diagram_type']}")
                print(f"   - 제목: {result.get('title', '없음')}")
                print(f"   - 요소 수: {result['elements_count']}")
                print(f"   - 관계 수: {result['relationships_count']}")
                print(f"   - 품질 점수: {result['quality_score']}/100")
                
                print(f"\n🔍 자연어 설명:")
                print(f"   {result['explanation']}")
                
                if result['issues']:
                    print(f"\n⚠️ 발견된 이슈:")
                    for issue in result['issues']:
                        print(f"   - {issue['message']} (라인 {issue.get('line', '?')})")
                
                if result['suggestions']:
                    print(f"\n💡 개선 제안:")
                    for suggestion in result['suggestions'][:3]:  # 처음 3개만
                        print(f"   - {suggestion['message']}")
                
                success_count += 1
                
            else:
                print(f"❌ 분석 실패: {result.get('error', 'Unknown error')}")
                print(f"   설명: {result.get('explanation', '없음')}")
                
        except Exception as e:
            print(f"❌ 테스트 중 오류: {str(e)}")
    
    # 결과 요약
    print(f"\n📊 테스트 결과 요약")
    print(f"총 테스트: {total_count}")
    print(f"성공: {success_count}")
    print(f"실패: {total_count - success_count}")
    print(f"성공률: {(success_count / total_count) * 100:.1f}%")
    
    return success_count >= 3  # 4개 중 3개 이상 성공하면 통과


def test_specific_features():
    """특정 기능들을 세부적으로 테스트"""
    print("\n🔬 세부 기능 테스트")
    print("=" * 60)
    
    analyzer = PlantUMLAnalyzer()
    
    # 1. 복잡도 분석 테스트
    print("\n1️⃣ 복잡도 분석 테스트")
    complex_code = """@startuml
class A
class B
class C
class D
class E

A --> B
B --> C
C --> D
D --> E
A --> C
B --> D
C --> E

@enduml"""
    
    result = analyzer.analyze(complex_code)
    if result["success"]:
        complexity = result["metadata"]["complexity_score"]
        print(f"✅ 복잡도 분석 성공: {complexity}")
        
        # 복잡도가 높으면 제안이 있어야 함
        high_complexity_suggestions = [
            s for s in result["quality"]["suggestions"] 
            if s["type"] == "complexity"
        ]
        if complexity > 10 and high_complexity_suggestions:
            print(f"✅ 복잡도 기반 제안 생성됨")
        else:
            print(f"ℹ️ 복잡도: {complexity} (제안 조건 미충족)")
    else:
        print(f"❌ 복잡도 분석 실패")
    
    # 2. 품질 점수 테스트
    print("\n2️⃣ 품질 점수 테스트")
    good_code = """@startuml
title 잘 작성된 다이어그램

participant "사용자" as user
participant "시스템" as system

user -> system: 요청
system -> user: 응답

@enduml"""
    
    result = analyzer.analyze(good_code)
    if result["success"]:
        quality_score = result["quality_score"]
        print(f"✅ 좋은 코드 품질 점수: {quality_score}/100")
        
        if quality_score > 80:
            print(f"✅ 높은 품질 점수 확인")
        else:
            print(f"⚠️ 예상보다 낮은 품질 점수")
    else:
        print(f"❌ 품질 점수 테스트 실패")
    
    # 3. 오류 감지 테스트
    print("\n3️⃣ 오류 감지 테스트")
    bad_code = """
participant User
User -> System
// 잘못된 형식
"""
    
    result = analyzer.analyze(bad_code)
    if result["success"]:
        issues = result["quality"]["issues"]
        if issues:
            print(f"✅ 오류 감지 성공: {len(issues)}개 이슈 발견")
            for issue in issues:
                print(f"   - {issue['message']}")
        else:
            print(f"⚠️ 오류가 있어야 하는데 감지되지 않음")
    else:
        print(f"✅ 오류 코드 정상적으로 실패 처리")


def main():
    """메인 테스트 함수"""
    setup_test_logging()
    
    print("🚀 Task-202: PlantUML 코드 분석 및 설명 도구 테스트")
    print("=" * 80)
    
    try:
        # 1. 기본 분석기 테스트
        basic_test_passed = test_plantuml_analyzer()
        
        # 2. 세부 기능 테스트
        test_specific_features()
        
        # 최종 결과
        print("\n🏁 최종 테스트 결과")
        print("=" * 80)
        
        if basic_test_passed:
            print("✅ 모든 핵심 테스트 통과!")
            print("🎉 Task-202 구현 완료")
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
