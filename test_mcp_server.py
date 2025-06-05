#!/usr/bin/env python3
"""
PlantUMLMCP 서버 테스트 스크립트

FastMCP 기본 구조가 정상적으로 작동하는지 확인합니다.
"""

import sys
import asyncio
import json
from pathlib import Path

# 프로젝트 루트를 경로에 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

try:
    from mcp_server.server import PlantUMLMCPServer, create_server
    from mcp_server.config import MCPConfig
    from mcp_server.exceptions import PlantUMLMCPError
    print("✅ 모든 모듈 import 성공")
except ImportError as e:
    print(f"❌ 모듈 import 실패: {e}")
    sys.exit(1)


async def test_basic_initialization():
    """기본 초기화 테스트"""
    print("\n🧪 기본 초기화 테스트 시작...")
    
    try:
        # 설정 생성 테스트
        config = MCPConfig()
        print(f"✅ 설정 생성 성공: {config}")
        
        # 설정 검증 테스트
        if config.validate():
            print("✅ 설정 검증 성공")
        else:
            print("❌ 설정 검증 실패")
            return False
        
        # 서버 생성 테스트
        server = PlantUMLMCPServer(config)
        print(f"✅ 서버 생성 성공: {server.config.server_name}")
        
        # 초기화 테스트
        await server.initialize()
        print("✅ 서버 초기화 성공")
        
        # 헬스 체크 테스트
        health = await server.health_check()
        print(f"✅ 헬스 체크 성공: {health['status']}")
        
        return True
        
    except Exception as e:
        print(f"❌ 초기화 테스트 실패: {e}")
        return False


async def test_mcp_tools():
    """MCP 도구 테스트"""
    print("\n🛠️ MCP 도구 테스트 시작...")
    
    try:
        server = await create_server()
        mcp = server.get_mcp_instance()
        
        # 등록된 도구 확인
        print(f"✅ MCP 인스턴스 생성 성공")
        print(f"📊 서버 상태: {server.is_running}")
        
        return True
        
    except Exception as e:
        print(f"❌ MCP 도구 테스트 실패: {e}")
        return False


async def test_configuration():
    """설정 테스트"""
    print("\n⚙️ 설정 테스트 시작...")
    
    try:
        config = MCPConfig()
        
        # 설정 딕셔너리 변환
        config_dict = config.to_dict()
        print(f"✅ 설정 딕셔너리 변환 성공")
        
        # 메모리 사용량 체크
        memory = config.get_memory_usage()
        print(f"✅ 메모리 정보 수집 성공: {memory['rss_mb']:.1f}MB")
        
        # 업타임 체크
        uptime = config.get_uptime_string()
        print(f"✅ 업타임 정보 수집 성공: {uptime}")
        
        return True
        
    except Exception as e:
        print(f"❌ 설정 테스트 실패: {e}")
        return False


async def main():
    """메인 테스트 함수"""
    print("🚀 PlantUMLMCP Phase 2 Task-199 테스트 시작")
    print("=" * 60)
    
    test_results = []
    
    # 기본 초기화 테스트
    result1 = await test_basic_initialization()
    test_results.append(("기본 초기화", result1))
    
    # MCP 도구 테스트
    result2 = await test_mcp_tools()
    test_results.append(("MCP 도구", result2))
    
    # 설정 테스트
    result3 = await test_configuration()
    test_results.append(("설정 시스템", result3))
    
    # 결과 출력
    print("\n" + "=" * 60)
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
        print("✅ Task-199: FastMCP 프레임워크 설정 및 기본 구조 - 성공!")
        print("\n🎉 Phase 2 첫 번째 작업이 완료되었습니다!")
        print("📡 Claude Desktop 연동 준비 완료")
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
