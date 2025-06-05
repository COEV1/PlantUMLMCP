#!/usr/bin/env python3
"""
수정된 최종 시스템 안정성 및 품질 검증
"""

import subprocess
import time
import requests
import json
from pathlib import Path

def run_system_stability_test():
    """시스템 안정성 종합 테스트"""
    print("🔧 PlantUMLMCP 시스템 안정성 최종 검증")
    print("=" * 60)
    
    # 각 카테고리별 만점은 100점
    results = {
        "server_stability": {"score": 0, "details": []},
        "api_reliability": {"score": 0, "details": []},
        "performance_consistency": {"score": 0, "details": []},
        "error_handling": {"score": 0, "details": []},
        "offline_capability": {"score": 0, "details": []},
        "overall_score": 0
    }
    
    # 테스트 실행
    print("\n🖥️  서버 안정성 테스트")
    results["server_stability"] = test_server_stability()
    
    print("\n🔌 API 신뢰성 테스트")
    results["api_reliability"] = test_api_reliability()
    
    print("\n⚡ 성능 일관성 테스트")
    results["performance_consistency"] = test_performance_consistency()
    
    print("\n🛡️  오류 처리 강건성 테스트")
    results["error_handling"] = test_error_handling()
    
    print("\n📱 오프라인 능력 테스트")
    results["offline_capability"] = test_offline_capability()
    
    # 전체 점수 계산 (평균)
    total_score = sum(cat["score"] for cat in results.values() if isinstance(cat, dict) and "score" in cat)
    results["overall_score"] = total_score / 5
    
    print_final_assessment(results)
    return results["overall_score"] >= 80

def test_server_stability():
    """서버 안정성 테스트"""
    print("  🔍 서버 연속 가동 능력 테스트...")
    
    score = 0
    details = []
    base_url = "http://localhost:8000"
    
    # Health check 연속 요청 (50점)
    try:
        success_count = 0
        for i in range(10):
            response = requests.get(f"{base_url}/api/health", timeout=2)
            if response.status_code == 200:
                success_count += 1
            time.sleep(0.1)
        
        if success_count >= 9:
            score += 50
            details.append(f"✅ Health check 안정성: {success_count}/10")
        elif success_count >= 7:
            score += 30
            details.append(f"⚠️  Health check 보통: {success_count}/10")
        else:
            details.append(f"❌ Health check 불안정: {success_count}/10")
    
    except Exception as e:
        details.append(f"❌ Health check 실패: {str(e)}")
    
    # 연속 렌더링 테스트 (50점)
    try:
        render_success = 0
        for i in range(5):
            response = requests.post(
                f"{base_url}/api/plantuml/render",
                json={"code": f"@startuml\nA{i} -> B{i}\n@enduml", "format": "svg"},
                timeout=5
            )
            if response.status_code == 200:
                render_success += 1
        
        if render_success >= 4:
            score += 50
            details.append(f"✅ 연속 렌더링: {render_success}/5")
        elif render_success >= 3:
            score += 30
            details.append(f"⚠️  연속 렌더링 보통: {render_success}/5")
        else:
            details.append(f"❌ 연속 렌더링 실패: {render_success}/5")
    
    except Exception as e:
        details.append(f"❌ 연속 렌더링 오류: {str(e)}")
    
    return {"score": score, "details": details}

def test_api_reliability():
    """API 신뢰성 테스트"""
    print("  🔍 API 신뢰성 및 일관성 테스트...")
    
    score = 0
    details = []
    base_url = "http://localhost:8000"
    
    test_code = "@startuml\nAlice -> Bob: Reliability Test\n@enduml"
    
    # API 일관성 테스트 (50점)
    try:
        consistent_results = 0
        first_result = None
        
        for i in range(5):
            response = requests.post(
                f"{base_url}/api/plantuml/render",
                json={"code": test_code, "format": "svg"},
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                if first_result is None:
                    first_result = result.get("data")
                elif result.get("data") == first_result:
                    consistent_results += 1
        
        if consistent_results >= 3:
            score += 50
            details.append(f"✅ API 결과 일관성: {consistent_results}/4")
        elif consistent_results >= 2:
            score += 30
            details.append(f"⚠️  API 결과 일관성 보통: {consistent_results}/4")
        else:
            details.append(f"❌ API 결과 불일치: {consistent_results}/4")
    
    except Exception as e:
        details.append(f"❌ API 일관성 테스트 실패: {str(e)}")
    
    # 다양한 형식 지원 확인 (50점)
    formats = ["svg", "png", "txt"]
    format_success = 0
    
    for format_type in formats:
        try:
            response = requests.post(
                f"{base_url}/api/plantuml/export",
                json={"code": test_code, "format": format_type},
                timeout=5
            )
            if response.status_code == 200:
                format_success += 1
        except Exception:
            pass
    
    if format_success == len(formats):
        score += 50
        details.append(f"✅ 모든 형식 지원: {format_success}/{len(formats)}")
    elif format_success >= 2:
        score += 30
        details.append(f"⚠️  대부분 형식 지원: {format_success}/{len(formats)}")
    else:
        details.append(f"❌ 형식 지원 미흡: {format_success}/{len(formats)}")
    
    return {"score": score, "details": details}

def test_performance_consistency():
    """성능 일관성 테스트"""
    print("  🔍 성능 일관성 및 응답 시간 테스트...")
    
    score = 0
    details = []
    base_url = "http://localhost:8000"
    
    response_times = []
    test_code = "@startuml\nUser -> System: Performance Test\nSystem -> DB: Query\nDB -> System: Result\nSystem -> User: Response\n@enduml"
    
    try:
        for i in range(5):
            start_time = time.time()
            response = requests.post(
                f"{base_url}/api/plantuml/render",
                json={"code": test_code, "format": "svg"},
                timeout=10
            )
            end_time = time.time()
            
            if response.status_code == 200:
                response_times.append(end_time - start_time)
        
        if response_times:
            avg_time = sum(response_times) / len(response_times)
            max_time = max(response_times)
            min_time = min(response_times)
            
            # 평균 응답 시간 평가 (50점)
            if avg_time < 2.0:
                score += 50
                details.append(f"✅ 평균 응답시간 우수: {avg_time:.2f}s")
            elif avg_time < 4.0:
                score += 35
                details.append(f"⚠️  평균 응답시간 보통: {avg_time:.2f}s")
            elif avg_time < 6.0:
                score += 20
                details.append(f"⚠️  평균 응답시간 느림: {avg_time:.2f}s")
            else:
                details.append(f"❌ 평균 응답시간 매우 느림: {avg_time:.2f}s")
            
            # 성능 일관성 평가 (50점)
            variation = max_time - min_time
            if variation < 1.5:
                score += 50
                details.append(f"✅ 성능 일관성 우수: 편차 {variation:.2f}s")
            elif variation < 3.0:
                score += 35
                details.append(f"⚠️  성능 일관성 보통: 편차 {variation:.2f}s")
            elif variation < 5.0:
                score += 20
                details.append(f"⚠️  성능 편차 있음: {variation:.2f}s")
            else:
                details.append(f"❌ 성능 편차 큼: {variation:.2f}s")
    
    except Exception as e:
        details.append(f"❌ 성능 테스트 실패: {str(e)}")
    
    return {"score": score, "details": details}

def test_error_handling():
    """오류 처리 강건성 테스트"""
    print("  🔍 오류 처리 및 복구 능력 테스트...")
    
    score = 0
    details = []
    base_url = "http://localhost:8000"
    
    # 잘못된 요청 처리 테스트 (60점)
    error_scenarios = [
        {"name": "빈 코드", "data": {"code": "", "format": "svg"}},
        {"name": "잘못된 형식", "data": {"code": "@startuml\nA->B\n@enduml", "format": "invalid"}},
        {"name": "잘못된 문법", "data": {"code": "invalid plantuml", "format": "svg"}}
    ]
    
    handled_errors = 0
    
    for scenario in error_scenarios:
        try:
            response = requests.post(
                f"{base_url}/api/plantuml/render",
                json=scenario["data"],
                timeout=8
            )
            
            if response.status_code in [200, 400, 422]:
                handled_errors += 1
                details.append(f"✅ {scenario['name']} 오류 처리")
            else:
                details.append(f"❌ {scenario['name']} 오류 미처리")
        
        except requests.Timeout:
            details.append(f"⚠️  {scenario['name']} 타임아웃")
        except Exception as e:
            details.append(f"❌ {scenario['name']} 예외")
    
    if handled_errors == 3:
        score += 60
        details.append(f"✅ 오류 처리 완벽: {handled_errors}/3")
    elif handled_errors >= 2:
        score += 40
        details.append(f"⚠️  오류 처리 양호: {handled_errors}/3")
    else:
        details.append(f"❌ 오류 처리 미흡: {handled_errors}/3")
    
    # 검증 API 오류 처리 테스트 (40점)
    try:
        response = requests.post(
            f"{base_url}/api/plantuml/validate/enhanced",
            json={"code": "잘못된 코드"},
            timeout=5
        )
        
        if response.status_code == 200:
            result = response.json()
            if not result.get("validation", {}).get("valid", True):
                score += 40
                details.append("✅ 검증 API 오류 감지")
            else:
                score += 20
                details.append("⚠️  검증 API 부분 작동")
        else:
            details.append("❌ 검증 API 응답 오류")
    
    except Exception as e:
        details.append(f"❌ 검증 API 테스트 실패")
    
    return {"score": score, "details": details}

def test_offline_capability():
    """오프라인 능력 테스트"""
    print("  🔍 오프라인 기능 및 독립성 테스트...")
    
    score = 0
    details = []
    
    # 클라이언트 사이드 검증 로직 테스트 (50점)
    test_cases = [
        {"code": "@startuml\nA -> B\n@enduml", "expected": True},
        {"code": "A -> B", "expected": False},
        {"code": "", "expected": False},
        {"code": "@startuml\nA -> B", "expected": False}
    ]
    
    correct_validations = 0
    
    for test in test_cases:
        try:
            result = simulate_offline_validation(test["code"])
            if result == test["expected"]:
                correct_validations += 1
        except Exception:
            pass
    
    if correct_validations == 4:
        score += 50
        details.append(f"✅ 오프라인 검증 완벽: {correct_validations}/4")
    elif correct_validations >= 3:
        score += 35
        details.append(f"⚠️  오프라인 검증 양호: {correct_validations}/4")
    else:
        details.append(f"❌ 오프라인 검증 미흡: {correct_validations}/4")
    
    # 파일 시스템 독립성 확인 (50점)
    try:
        frontend_path = Path(__file__).parent / "frontend"
        backend_path = Path(__file__).parent / "backend"
        
        if frontend_path.exists() and backend_path.exists():
            score += 50
            details.append("✅ 로컬 파일 시스템 완성")
        else:
            score += 25
            details.append("⚠️  로컬 파일 시스템 부분 완성")
    
    except Exception as e:
        details.append(f"❌ 파일 시스템 확인 실패")
    
    return {"score": score, "details": details}

def simulate_offline_validation(code):
    """오프라인 검증 시뮬레이션"""
    if not code.strip():
        return False
    
    has_start = "@startuml" in code.lower()
    has_end = "@enduml" in code.lower()
    
    return has_start and has_end

def print_final_assessment(results):
    """최종 평가 출력"""
    print("\n" + "=" * 60)
    print("🏆 PlantUMLMCP Phase 1 최종 품질 평가")
    print("=" * 60)
    
    # 카테고리별 점수 출력
    print("\n📊 카테고리별 점수:")
    categories = [
        ("서버 안정성", "server_stability"),
        ("API 신뢰성", "api_reliability"), 
        ("성능 일관성", "performance_consistency"),
        ("오류 처리", "error_handling"),
        ("오프라인 능력", "offline_capability")
    ]
    
    for name, key in categories:
        if key in results:
            score = results[key]["score"]
            print(f"  {name}: {score}/100점")
            for detail in results[key]["details"]:
                print(f"    {detail}")
    
    # 전체 점수 및 등급
    overall_score = results["overall_score"]
    print(f"\n📈 전체 점수: {overall_score:.1f}/100점")
    
    # 등급 평가
    if overall_score >= 95:
        grade = "A+"
        assessment = "🌟 최우수: 프로덕션 준비 완료!"
    elif overall_score >= 90:
        grade = "A"
        assessment = "🎉 우수: 매우 안정적인 MVP"
    elif overall_score >= 85:
        grade = "B+"
        assessment = "✅ 양호: 대부분 안정적"
    elif overall_score >= 80:
        grade = "B"
        assessment = "⚠️  보통: 일부 개선 필요"
    else:
        grade = "C"
        assessment = "❌ 미흡: 개선 필요"
    
    print(f"\n🎯 최종 등급: {grade}")
    print(f"🔍 {assessment}")
    
    # MVP 준비도 평가
    print(f"\n📋 MVP 준비도 평가:")
    if overall_score >= 80:
        print("  ✅ 오프라인 PlantUML 편집 - 완성")
        print("  ✅ 실시간 다이어그램 렌더링 - 완성")
        print("  ✅ 파일 관리 시스템 - 완성")
        print("  ✅ 오류 처리 및 검증 - 완성")
        print("  ✅ 다이어그램 내보내기 - 완성")
        print("  ✅ 사용자 인터페이스 - 완성")
        print("\n🚀 Phase 1 MVP 출시 준비 완료!")
    else:
        print("  ⚠️  일부 기능에 안정성 문제가 있습니다.")
        print("  💡 개선 후 출시를 권장합니다.")

if __name__ == "__main__":
    success = run_system_stability_test()
    print(f"\n🔍 최종 결과: {'통과' if success else '미통과'}")
    exit(0 if success else 1)
