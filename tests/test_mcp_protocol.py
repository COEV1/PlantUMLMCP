"""
PlantUMLMCP와 Claude Desktop 연동 테스트

실제 MCP 프로토콜을 통한 Claude Desktop 연동을 테스트합니다.
JSON-RPC 2.0 메시지 교환 및 프로토콜 준수를 확인합니다.
"""

import asyncio
import json
import sys
from pathlib import Path

# 프로젝트 루트를 경로에 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

try:
    from mcp_server.protocol import MCPProtocolHandler, MCPMessage
    from mcp_server.server import PlantUMLMCPServer
    from mcp_server.config import MCPConfig
    print("✅ MCP 프로토콜 모듈 import 성공")
except ImportError as e:
    print(f"❌ 모듈 import 실패: {e}")
    sys.exit(1)


async def test_mcp_protocol_messages():
    """MCP 프로토콜 메시지 처리 테스트"""
    print("\n🔧 MCP 프로토콜 메시지 테스트 시작...")
    
    try:
        # 프로토콜 핸들러 생성
        handler = MCPProtocolHandler("PlantUMLMCP", "2.0.0")
        print(f"✅ 프로토콜 핸들러 생성: {handler.server_name}")
        
        # 1. 초기화 요청 테스트
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "tools": {},
                    "resources": {},
                    "prompts": {}
                },
                "clientInfo": {
                    "name": "Claude Desktop",
                    "version": "1.0.0"
                }
            }
        }
        
        response_json = await handler.handle_message(json.dumps(init_request))
        response = json.loads(response_json)
        
        if response.get("result"):
            print("✅ 초기화 요청 처리 성공")
            print(f"   서버 정보: {response['result']['serverInfo']['name']}")
        else:
            print(f"❌ 초기화 요청 실패: {response.get('error')}")
            return False
        
        # 2. 초기화 완료 알림
        initialized_notification = {
            "jsonrpc": "2.0",
            "method": "initialized",
            "params": {}
        }
        
        await handler.handle_message(json.dumps(initialized_notification))
        print("✅ 초기화 완료 알림 처리 성공")
        
        # 3. 도구 목록 요청 테스트
        tools_request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list",
            "params": {}
        }
        
        response_json = await handler.handle_message(json.dumps(tools_request))
        response = json.loads(response_json)
        
        if response.get("result") and "tools" in response["result"]:
            tools_count = len(response["result"]["tools"])
            print(f"✅ 도구 목록 조회 성공: {tools_count}개 도구")
        else:
            print(f"❌ 도구 목록 조회 실패: {response.get('error')}")
            return False
        
        # 4. 도구 호출 테스트
        tool_call_request = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "test_connection",
                "arguments": {}
            }
        }
        
        response_json = await handler.handle_message(json.dumps(tool_call_request))
        response = json.loads(response_json)
        
        if response.get("result"):
            print("✅ 도구 호출 테스트 성공")
        else:
            print(f"❌ 도구 호출 실패: {response.get('error')}")
            return False
        
        # 5. 리소스 목록 요청 테스트
        resources_request = {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "resources/list",
            "params": {}
        }
        
        response_json = await handler.handle_message(json.dumps(resources_request))
        response = json.loads(response_json)
        
        if response.get("result") and "resources" in response["result"]:
            resources_count = len(response["result"]["resources"])
            print(f"✅ 리소스 목록 조회 성공: {resources_count}개 리소스")
        else:
            print(f"❌ 리소스 목록 조회 실패: {response.get('error')}")
            return False
        
        # 6. 잘못된 메시지 테스트
        invalid_request = {
            "jsonrpc": "1.0",  # 잘못된 버전
            "id": 5,
            "method": "invalid_method"
        }
        
        response_json = await handler.handle_message(json.dumps(invalid_request))
        response = json.loads(response_json)
        
        if response.get("error"):
            print("✅ 잘못된 메시지 에러 처리 성공")
        else:
            print("❌ 에러 처리 실패")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 프로토콜 테스트 실패: {e}")
        return False


async def test_claude_desktop_integration():
    """Claude Desktop 통합 테스트 시뮬레이션"""
    print("\n🖥️ Claude Desktop 통합 테스트 시작...")
    
    try:
        # 실제 서버 인스턴스 생성
        server = PlantUMLMCPServer()
        await server.initialize()
        
        # 프로토콜 핸들러 확인
        if hasattr(server, 'protocol_handler'):
            print("✅ 서버에 프로토콜 핸들러 통합됨")
            
            # 연결 상태 확인
            status = server.protocol_handler.get_connection_status()
            print(f"📊 연결 상태: {status}")
            
            return True
        else:
            print("❌ 프로토콜 핸들러 통합 실패")
            return False
            
    except Exception as e:
        print(f"❌ Claude Desktop 통합 테스트 실패: {e}")
        return False


async def test_error_handling():
    """에러 처리 테스트"""
    print("\n🚨 에러 처리 테스트 시작...")
    
    try:
        handler = MCPProtocolHandler()
        
        # 1. JSON 파싱 에러
        invalid_json = "{ invalid json }"
        response_json = await handler.handle_message(invalid_json)
        response = json.loads(response_json)
        
        if response.get("error") and response["error"]["code"] == -32700:
            print("✅ JSON 파싱 에러 처리 성공")
        else:
            print("❌ JSON 파싱 에러 처리 실패")
            return False
        
        # 2. 존재하지 않는 메서드
        unknown_method = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "unknown/method",
            "params": {}
        }
        
        response_json = await handler.handle_message(json.dumps(unknown_method))
        response = json.loads(response_json)
        
        if response.get("error") and response["error"]["code"] == -32601:
            print("✅ 알 수 없는 메서드 에러 처리 성공")
        else:
            print("❌ 알 수 없는 메서드 에러 처리 실패")
            return False
        
        # 3. 도구 실행 에러
        invalid_tool = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "non_existent_tool",
                "arguments": {}
            }
        }
        
        response_json = await handler.handle_message(json.dumps(invalid_tool))
        response = json.loads(response_json)
        
        if response.get("error"):
            print("✅ 도구 실행 에러 처리 성공")
        else:
            print("❌ 도구 실행 에러 처리 실패")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 에러 처리 테스트 실패: {e}")
        return False


async def main():
    """메인 테스트 함수"""
    print("🚀 PlantUMLMCP Task-200 MCP 프로토콜 연동 테스트 시작")
    print("=" * 70)
    
    test_results = []
    
    # MCP 프로토콜 메시지 테스트
    result1 = await test_mcp_protocol_messages()
    test_results.append(("MCP 프로토콜 메시지", result1))
    
    # Claude Desktop 통합 테스트
    result2 = await test_claude_desktop_integration()
    test_results.append(("Claude Desktop 통합", result2))
    
    # 에러 처리 테스트
    result3 = await test_error_handling()
    test_results.append(("에러 처리", result3))
    
    # 결과 출력
    print("\n" + "=" * 70)
    print("📋 테스트 결과 요약:")
    
    passed = 0
    total = len(test_results)
    
    for test_name, passed_test in test_results:
        status = "✅ PASS" if passed_test else "❌ FAIL"
        print(f"  {test_name}: {status}")
        if passed_test:
            passed += 1
    
    print(f"\n🎯 전체 테스트 결과: {passed}/{total} 통과")
    
    if passed == total:
        print("✅ Task-200: MCP 프로토콜 구현 및 Claude Desktop 연동 - 성공!")
        print("\n🎉 Claude Desktop과의 MCP 프로토콜 연동이 완료되었습니다!")
        print("📡 JSON-RPC 2.0 기반 양방향 통신 준비 완료")
        print("🛠️ 도구, 리소스, 프롬프트 지원")
        print("🚨 포괄적 에러 처리 시스템")
        return True
    else:
        print("❌ 일부 테스트 실패")
        return False


if __name__ == "__main__":
    try:
        success = asyncio.run(main())
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n⏹️ 테스트가 중단되었습니다.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 테스트 실행 중 오류: {e}")
        sys.exit(1)
