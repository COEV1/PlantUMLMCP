"""
고급 PlantUML 렌더링 테스트 - PNG, 다양한 다이어그램 타입, 검증
"""

import requests
import json
import base64
from pathlib import Path

def test_advanced_rendering():
    """고급 렌더링 기능 테스트"""
    
    base_url = "http://localhost:8001"
    api_url = f"{base_url}/api/plantuml"
    
    print("🎨 Advanced PlantUML Rendering Tests")
    print("=" * 50)
    
    # 다양한 다이어그램 타입 테스트
    diagrams = {
        "class": """
@startuml
class User {
  +id: String
  +name: String
  +email: String
  +login(): Boolean
  +logout(): void
}

class Order {
  +id: String
  +userId: String
  +amount: Double
  +calculateTotal(): Double
}

User ||--o{ Order: places
@enduml
        """.strip(),
        
        "activity": """
@startuml
start
:User logs in;
if (Valid credentials?) then (yes)
  :Load user profile;
  :Show dashboard;
else (no)
  :Show error message;
endif
stop
@enduml
        """.strip(),
        
        "usecase": """
@startuml
actor User
rectangle System {
  usecase "Login" as UC1
  usecase "View Profile" as UC2
  usecase "Edit Profile" as UC3
}

User --> UC1
User --> UC2
User --> UC3
@enduml
        """.strip()
    }
    
    results = {}
    
    # 1. SVG 렌더링 테스트 (모든 타입)
    print("\n1. Testing SVG rendering for different diagram types...")
    for diagram_type, code in diagrams.items():
        try:
            payload = {"code": code, "format": "svg"}
            response = requests.post(f"{api_url}/render", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                if data["success"]:
                    svg_size = len(data["data"])
                    print(f"   ✅ {diagram_type}: {svg_size:,} chars")
                    
                    # SVG 파일 저장
                    svg_file = f"/Users/donaldkim/Project/PlantUMLMCP/{diagram_type}_diagram.svg"
                    with open(svg_file, "w", encoding="utf-8") as f:
                        f.write(data["data"])
                    
                    results[f"{diagram_type}_svg"] = {"success": True, "size": svg_size}
                else:
                    print(f"   ❌ {diagram_type}: {data['error']}")
                    results[f"{diagram_type}_svg"] = {"success": False, "error": data["error"]}
        except Exception as e:
            print(f"   ❌ {diagram_type}: {e}")
            results[f"{diagram_type}_svg"] = {"success": False, "error": str(e)}
    
    # 2. PNG 렌더링 테스트
    print("\n2. Testing PNG rendering...")
    try:
        payload = {"code": diagrams["class"], "format": "png"}
        response = requests.post(f"{api_url}/render", json=payload)
        
        if response.status_code == 200:
            data = response.json()
            if data["success"]:
                # Base64 디코딩하여 PNG 저장
                png_data = base64.b64decode(data["data"])
                png_file = "/Users/donaldkim/Project/PlantUMLMCP/class_diagram.png"
                with open(png_file, "wb") as f:
                    f.write(png_data)
                
                print(f"   ✅ PNG: {len(png_data):,} bytes saved")
                results["png_test"] = {"success": True, "size": len(png_data)}
            else:
                print(f"   ❌ PNG failed: {data['error']}")
                results["png_test"] = {"success": False, "error": data["error"]}
    except Exception as e:
        print(f"   ❌ PNG error: {e}")
        results["png_test"] = {"success": False, "error": str(e)}
    
    # 3. 문법 검증 테스트
    print("\n3. Testing syntax validation...")
    test_cases = [
        {"name": "Valid", "code": "@startuml\nA -> B\n@enduml", "expected": True},
        {"name": "Missing start", "code": "A -> B\n@enduml", "expected": False},
        {"name": "Missing end", "code": "@startuml\nA -> B", "expected": False},
        {"name": "Empty", "code": "", "expected": False}
    ]
    
    for test_case in test_cases:
        try:
            payload = {"code": test_case["code"]}
            response = requests.post(f"{api_url}/validate", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                is_valid = data["valid"]
                expected = test_case["expected"]
                
                if is_valid == expected:
                    print(f"   ✅ {test_case['name']}: {is_valid}")
                    results[f"validation_{test_case['name'].lower()}"] = {"success": True, "valid": is_valid}
                else:
                    print(f"   ❌ {test_case['name']}: {is_valid} (expected {expected})")
                    results[f"validation_{test_case['name'].lower()}"] = {"success": False, "valid": is_valid, "expected": expected}
        except Exception as e:
            print(f"   ❌ {test_case['name']}: {e}")
            results[f"validation_{test_case['name'].lower()}"] = {"success": False, "error": str(e)}
    
    print("\n" + "=" * 50)
    print("📊 Advanced Test Results Summary")
    print("=" * 50)
    
    total_tests = len(results)
    passed_tests = sum(1 for r in results.values() if r.get("success", False))
    
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")
    print(f"Success Rate: {(passed_tests/total_tests*100):.1f}%")
    
    # 결과 저장
    with open("/Users/donaldkim/Project/PlantUMLMCP/advanced_test_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Results saved to advanced_test_results.json")
    return results

if __name__ == "__main__":
    test_advanced_rendering()
