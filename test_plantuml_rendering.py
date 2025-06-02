"""
PlantUML 렌더링 API 종합 테스트
다이어그램 생성, 형식 변환, 오프라인/온라인 모드 테스트
"""

import asyncio
import requests
import json
import base64
from pathlib import Path


class PlantUMLRenderingTester:
    """PlantUML 렌더링 API 테스트 클래스"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api/plantuml"
        
        # 테스트용 다이어그램 코드들
        self.test_diagrams = {
            "sequence": "@startuml\ntitle Authentication Sequence\nactor User\nparticipant \"Web App\" as App\nUser -> App: Login Request\nApp -> User: Login Success\n@enduml",
            "class": "@startuml\nclass User {\n+id: String\n+name: String\n+login(): Boolean\n}\nclass Order {\n+id: String\n+userId: String\n}\nUser ||--o{ Order: places\n@enduml"
        }
    
    def test_engine_status(self):
        """엔진 상태 테스트"""
        print("🔧 Testing PlantUML Engine Status...")
        
        try:
            response = requests.get(f"{self.api_url}/engine/status")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Engine Status: {data['status']}")
                print(f"   Offline Capable: {data['engine_info']['offline_capable']}")
                print(f"   Test Result: {data['test_result']}")
                return data
            else:
                print(f"❌ Engine status failed: {response.status_code}")
                return None
        except Exception as e:
            print(f"❌ Engine status error: {e}")
            return None
    
    def test_basic_rendering(self):
        """기본 렌더링 테스트 (모든 형식)"""
        print("\n🎨 Testing Basic Rendering...")
        
        formats = ["svg", "png", "txt"]
        test_code = self.test_diagrams["sequence"]
        results = {}
        
        for format_type in formats:
            print(f"\n   Testing {format_type.upper()} format...")
            
            try:
                payload = {"code": test_code, "format": format_type}
                response = requests.post(f"{self.api_url}/render", json=payload)
                
                if response.status_code == 200:
                    data = response.json()
                    if data["success"]:
                        output_size = len(data["data"])
                        print(f"   ✅ {format_type.upper()}: Success ({output_size:,} chars)")
                        results[format_type] = {"success": True, "size": output_size}
                    else:
                        print(f"   ❌ {format_type.upper()}: Failed - {data['error']}")
                        results[format_type] = {"success": False, "error": data["error"]}
                else:
                    print(f"   ❌ {format_type.upper()}: HTTP {response.status_code}")
                    results[format_type] = {"success": False, "error": f"HTTP {response.status_code}"}
                    
            except Exception as e:
                print(f"   ❌ {format_type.upper()}: Exception - {e}")
                results[format_type] = {"success": False, "error": str(e)}
        
        return results
    
    def test_syntax_validation(self):
        """문법 검증 테스트"""
        print("\n✅ Testing Syntax Validation...")
        
        test_cases = [
            {"name": "Valid syntax", "code": "@startuml\nAlice -> Bob: Hello\n@enduml", "expected": True},
            {"name": "Missing @startuml", "code": "Alice -> Bob: Hello\n@enduml", "expected": False},
            {"name": "Empty code", "code": "", "expected": False}
        ]
        
        results = {}
        
        for test_case in test_cases:
            print(f"\n   Testing: {test_case['name']}")
            
            try:
                payload = {"code": test_case["code"]}
                response = requests.post(f"{self.api_url}/validate", json=payload)
                
                if response.status_code == 200:
                    data = response.json()
                    is_valid = data["valid"]
                    expected = test_case["expected"]
                    
                    if is_valid == expected:
                        print(f"   ✅ Passed: Valid={is_valid}")
                        results[test_case["name"]] = {"success": True, "valid": is_valid}
                    else:
                        print(f"   ❌ Failed: Valid={is_valid} (expected {expected})")
                        results[test_case["name"]] = {"success": False, "valid": is_valid, "expected": expected}
                else:
                    print(f"   ❌ HTTP Error: {response.status_code}")
                    results[test_case["name"]] = {"success": False, "error": f"HTTP {response.status_code}"}
                    
            except Exception as e:
                print(f"   ❌ Exception: {e}")
                results[test_case["name"]] = {"success": False, "error": str(e)}
        
        return results
    
    def run_comprehensive_test(self):
        """종합 테스트 실행"""
        print("🚀 PlantUML Rendering API Comprehensive Test")
        print("=" * 60)
        
        results = {}
        
        # 1. 엔진 상태 확인
        results["engine_status"] = self.test_engine_status()
        
        # 2. 기본 렌더링 테스트
        results["basic_rendering"] = self.test_basic_rendering()
        
        # 3. 문법 검증 테스트
        results["syntax_validation"] = self.test_syntax_validation()
        
        # 결과 요약
        print("\n" + "=" * 60)
        print("📊 Test Results Summary")
        print("=" * 60)
        
        total_tests = 0
        passed_tests = 0
        
        for category, category_results in results.items():
            if isinstance(category_results, dict):
                for test_name, test_result in category_results.items():
                    if isinstance(test_result, dict) and "success" in test_result:
                        total_tests += 1
                        if test_result["success"]:
                            passed_tests += 1
        
        print(f"Total Tests: {total_tests}")
        print(f"Passed: {passed_tests}")
        print(f"Failed: {total_tests - passed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests*100):.1f}%" if total_tests > 0 else "No tests")
        
        # 결과를 JSON 파일로 저장
        with open("plantuml_rendering_test_results.json", "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 Detailed results saved to: plantuml_rendering_test_results.json")
        
        return results


if __name__ == "__main__":
    print("🚀 Starting PlantUML Rendering API Test...")
    
    try:
        # 테스트 실행
        tester = PlantUMLRenderingTester()
        results = tester.run_comprehensive_test()
        
        print("\n🎉 Testing completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
