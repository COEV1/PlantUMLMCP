#!/usr/bin/env python3
"""
MCP 서버 테스트 스크립트
수정된 설정으로 MCP 서버가 정상적으로 시작되는지 테스트합니다.
"""

import os
import sys
import time
import signal
import subprocess
import threading
from pathlib import Path

# 프로젝트 루트 경로를 Python 경로에 추가
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_colored(message, color=Colors.ENDC):
    print(f"{color}{message}{Colors.ENDC}")

def test_mcp_server_initialization():
    """MCP 서버 초기화 테스트"""
    print_colored("🔧 MCP 서버 초기화 테스트...", Colors.BLUE)
    
    try:
        from mcp_server.config import MCPConfig
        from mcp_server.server import PlantUMLMCPServer
        
        # 설정 생성 및 검증
        config = MCPConfig()
        print_colored(f"   ✅ 설정 로드 완료: {config.server_name}", Colors.GREEN)
        
        if config.validate():
            print_colored("   ✅ 설정 검증 통과", Colors.GREEN)
        else:
            print_colored("   ❌ 설정 검증 실패", Colors.FAIL)
            return False
        
        # 서버 인스턴스 생성
        server = PlantUMLMCPServer(config)
        print_colored("   ✅ 서버 인스턴스 생성 완료", Colors.GREEN)
        
        return True
        
    except Exception as e:
        print_colored(f"   ❌ 초기화 실패: {e}", Colors.FAIL)
        return False

def test_mcp_server_tools_registration():
    """MCP 서버 도구 등록 테스트"""
    print_colored("🛠️ MCP 도구 등록 테스트...", Colors.BLUE)
    
    try:
        from mcp_server.config import MCPConfig
        from mcp_server.server import create_server
        import asyncio
        
        async def test_tools():
            config = MCPConfig()
            server = await create_server(config)
            
            # FastMCP 인스턴스에서 도구 목록 확인
            mcp_instance = server.get_mcp_instance()
            
            # FastMCP v2의 도구 접근 방식 확인
            tools_count = 0
            tool_names = []
            
            # FastMCP의 _mcp_list_tools 메서드 사용
            try:
                if hasattr(mcp_instance, '_mcp_list_tools'):
                    tools_list = await mcp_instance._mcp_list_tools()
                    if 'tools' in tools_list:
                        tools_count = len(tools_list['tools'])
                        tool_names = [tool['name'] for tool in tools_list['tools']]
                        print_colored(f"   ✅ 등록된 도구: {tools_count}개", Colors.GREEN)
                        
                        # 등록된 도구 이름 출력
                        if tool_names:
                            print_colored(f"   📋 도구 목록: {', '.join(tool_names)}", Colors.BLUE)
                        
                        # 기본 도구들이 등록되었는지 확인
                        expected_tools = ["get_server_info", "test_connection", "get_supported_features"]
                        
                        for tool in expected_tools:
                            if tool in tool_names:
                                print_colored(f"   ✅ {tool} 도구 등록됨", Colors.GREEN)
                            else:
                                print_colored(f"   ⚠️  {tool} 도구 누락", Colors.WARNING)
                        
                        return True
                    else:
                        print_colored("   ❌ 도구 목록이 비어있음", Colors.FAIL)
                        return False
                else:
                    print_colored("   ❌ _mcp_list_tools 메서드를 찾을 수 없음", Colors.FAIL)
                    return False
            except Exception as e:
                print_colored(f"   ❌ 도구 목록 조회 실패: {e}", Colors.FAIL)
                return False
        
        result = asyncio.run(test_tools())
        return result
        
    except Exception as e:
        print_colored(f"   ❌ 도구 등록 테스트 실패: {e}", Colors.FAIL)
        return False

def test_mcp_server_startup():
    """MCP 서버 시작 테스트 (백그라운드)"""
    print_colored("🚀 MCP 서버 시작 테스트...", Colors.BLUE)
    
    try:
        # 서버 프로세스 시작
        venv_python = project_root / "venv" / "bin" / "python"
        if not venv_python.exists():
            venv_python = "python3"
        
        server_script = project_root / "run_mcp_server.py"
        
        process = subprocess.Popen(
            [str(venv_python), str(server_script)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd=str(project_root)
        )
        
        print_colored(f"   🔄 서버 프로세스 시작됨 (PID: {process.pid})", Colors.BLUE)
        
        # 서버 시작 대기
        time.sleep(10)
        
        # 프로세스 상태 확인
        if process.poll() is None:
            print_colored("   ✅ MCP 서버가 성공적으로 시작되었습니다", Colors.GREEN)
            
            # 로그 확인
            log_file = project_root / "mcp_server.log"
            if log_file.exists():
                print_colored("   📋 서버 로그 확인:", Colors.BLUE)
                with open(log_file, 'r') as f:
                    recent_logs = f.readlines()[-5:]  # 최근 5줄
                    for log in recent_logs:
                        if log.strip():
                            print_colored(f"      {log.strip()}", Colors.WARNING)
            
            # 프로세스 종료
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
            
            print_colored("   ✅ 서버 테스트 완료 및 정리됨", Colors.GREEN)
            return True
        else:
            # 프로세스가 종료된 경우 오류 확인
            stdout, stderr = process.communicate()
            print_colored("   ❌ 서버 시작 실패", Colors.FAIL)
            if stderr:
                print_colored(f"   오류: {stderr[:200]}...", Colors.FAIL)
            return False
            
    except Exception as e:
        print_colored(f"   ❌ 서버 시작 테스트 실패: {e}", Colors.FAIL)
        return False

def test_backend_integration():
    """백엔드 통합 테스트"""
    print_colored("🔗 백엔드 통합 테스트...", Colors.BLUE)
    
    try:
        # 백엔드 설정 확인
        backend_path = project_root / "backend"
        sys.path.insert(0, str(backend_path))
        
        from backend.config import settings
        
        print_colored(f"   ✅ 백엔드 설정 로드: {settings.APP_NAME}", Colors.GREEN)
        print_colored(f"   📍 백엔드 포트: {settings.PORT}", Colors.GREEN)
        print_colored(f"   🔧 MCP 연동: {settings.MCP_ENABLED}", Colors.GREEN)
        
        if hasattr(settings, 'MCP_TRANSPORT'):
            print_colored(f"   📡 MCP 전송모드: {settings.MCP_TRANSPORT}", Colors.GREEN)
        
        return True
        
    except Exception as e:
        print_colored(f"   ❌ 백엔드 통합 테스트 실패: {e}", Colors.FAIL)
        return False

def test_json_parsing_fix():
    """JSON 파싱 오류 해결 확인 테스트 (v2.0.1)"""
    print_colored("   📡 JSON-RPC 프로토콜 테스트 중...", Colors.BLUE)
    
    try:
        # MCP 서버를 STDIO 모드로 시작
        mcp_script = project_root / "run_mcp_server.py"
        venv_python = project_root / "venv" / "bin" / "python"
        
        if not venv_python.exists():
            venv_python = "python3"
        
        env = os.environ.copy()
        env["MCP_ONLY"] = "true"  # v2.0.1 새 기능
        
        proc = subprocess.Popen([
            str(venv_python), str(mcp_script)
        ], stdin=subprocess.PIPE, stdout=subprocess.PIPE, 
           stderr=subprocess.PIPE, env=env, text=True)
        
        # 초기화 메시지 전송
        init_message = '{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "test", "version": "1.0.0"}}}\n'
        
        proc.stdin.write(init_message)
        proc.stdin.flush()
        
        # 응답 대기 (타임아웃 5초)
        try:
            response = proc.stdout.readline()
            stderr_output = proc.stderr.read()
            
            # JSON 파싱 테스트
            import json
            response_data = json.loads(response.strip())
            
            # STDERR에 로그가 출력되지 않았는지 확인 (v2.0.1 수정사항)
            if stderr_output.strip():
                print_colored(f"   ⚠️ STDERR에 출력 발견 (수정 필요): {stderr_output[:100]}...", Colors.WARNING)
                return False
            
            # 정상적인 JSON-RPC 응답 확인
            if response_data.get("jsonrpc") == "2.0" and "result" in response_data:
                print_colored("   ✅ JSON-RPC 프로토콜 정상 작동", Colors.GREEN)
                print_colored("   ✅ STDERR 출력 없음 (v2.0.1 수정사항)", Colors.GREEN)
                return True
            else:
                print_colored(f"   ❌ 잘못된 JSON-RPC 응답: {response_data}", Colors.FAIL)
                return False
                
        except json.JSONDecodeError as e:
            print_colored(f"   ❌ JSON 파싱 실패: {e}", Colors.FAIL)
            print_colored(f"   📄 Raw 응답: {response}", Colors.WARNING)
            return False
        except Exception as e:
            print_colored(f"   ❌ 응답 처리 오류: {e}", Colors.FAIL)
            return False
        finally:
            proc.terminate()
            proc.wait()
            
    except Exception as e:
        print_colored(f"   ❌ JSON 파싱 테스트 실패: {e}", Colors.FAIL)
        return False

def main():
    """메인 테스트 함수"""
    print_colored("🧪 PlantUMLMCP MCP 서버 테스트 시작", Colors.HEADER + Colors.BOLD)
    print_colored("=" * 60, Colors.HEADER)
    
    test_results = []
    
    # 1. 초기화 테스트
    print_colored("\n1️⃣ 초기화 테스트", Colors.BLUE + Colors.BOLD)
    test_results.append(("초기화", test_mcp_server_initialization()))
    
    # 2. 도구 등록 테스트
    print_colored("\n2️⃣ 도구 등록 테스트", Colors.BLUE + Colors.BOLD)
    test_results.append(("도구 등록", test_mcp_server_tools_registration()))
    
    # 3. 서버 시작 테스트
    print_colored("\n3️⃣ 서버 시작 테스트", Colors.BLUE + Colors.BOLD)
    test_results.append(("서버 시작", test_mcp_server_startup()))
    
    # 4. JSON 파싱 오류 해결 테스트 (v2.0.1)
    print_colored("\n4️⃣ JSON 파싱 오류 해결 테스트", Colors.BLUE + Colors.BOLD)
    test_results.append(("JSON 파싱 수정", test_json_parsing_fix()))
    
    # 5. 백엔드 통합 테스트
    print_colored("\n5️⃣ 백엔드 통합 테스트", Colors.BLUE + Colors.BOLD)
    test_results.append(("백엔드 통합", test_backend_integration()))
    
    # 결과 요약
    print_colored("\n" + "=" * 60, Colors.HEADER)
    print_colored("📊 테스트 결과 요약", Colors.HEADER + Colors.BOLD)
    
    passed = 0
    failed = 0
    
    for test_name, result in test_results:
        if result:
            print_colored(f"   ✅ {test_name}: 통과", Colors.GREEN)
            passed += 1
        else:
            print_colored(f"   ❌ {test_name}: 실패", Colors.FAIL)
            failed += 1
    
    print_colored(f"\n📈 총 {len(test_results)}개 테스트 중 {passed}개 통과, {failed}개 실패", 
                 Colors.GREEN if failed == 0 else Colors.WARNING)
    
    if failed == 0:
        print_colored("🎉 모든 테스트가 성공적으로 완료되었습니다!", Colors.GREEN + Colors.BOLD)
        return True
    else:
        print_colored("⚠️  일부 테스트가 실패했습니다. 위의 오류를 확인하세요.", Colors.WARNING)
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
