"""
PlantUML 렌더링 API 간단 테스트
"""

import requests
import json

def test_plantuml_api():
    """PlantUML API 테스트"""
    
    base_url = "http://localhost:8000"
    api_url = f"{base_url}/api/plantuml"
    
    print("🔧 Testing PlantUML API...")
    
    # 1. 엔진 상태 테스트
    try:
        print("\n1. Testing engine status...")
        response = requests.get(f"{api_url}/test")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Engine ready: {data.get('engine_ready', False)}")
            print(f"Message: {data.get('message', '')}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Connection error: {e}")
        return False
    
    # 2. SVG 렌더링 테스트
    try:
        print("\n2. Testing SVG rendering...")
        test_code = """
@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml
        """.strip()
        
        payload = {
            "code": test_code,
            "format": "svg"
        }
        
        response = requests.post(f"{api_url}/render", json=payload)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if data["success"]:
                svg_size = len(data["data"])
                print(f"✅ SVG rendering successful! Size: {svg_size:,} characters")
                
                # SVG를 파일로 저장
                with open("test_diagram.svg", "w", encoding="utf-8") as f:
                    f.write(data["data"])
                print("📄 SVG saved as test_diagram.svg")
                
            else:
                print(f"❌ Rendering failed: {data.get('error', 'Unknown error')}")
        else:
            print(f"❌ HTTP Error: {response.text}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    # 3. 문법 검증 테스트
    try:
        print("\n3. Testing syntax validation...")
        
        # 유효한 코드
        valid_code = "@startuml\nAlice -> Bob: Test\n@enduml"
        payload = {"code": valid_code}
        response = requests.post(f"{api_url}/validate", json=payload)
        
        if response.status_code == 200:
            data = response.json()
            print(f"Valid code test: {data['valid']} (expected: True)")
        
        # 무효한 코드
        invalid_code = "Alice -> Bob: Test"  # Missing @startuml/@enduml
        payload = {"code": invalid_code}
        response = requests.post(f"{api_url}/validate", json=payload)
        
        if response.status_code == 200:
            data = response.json()
            print(f"Invalid code test: {data['valid']} (expected: False)")
            
    except Exception as e:
        print(f"❌ Validation test error: {e}")
    
    print("\n✅ PlantUML API testing completed!")
    return True

if __name__ == "__main__":
    test_plantuml_api()
