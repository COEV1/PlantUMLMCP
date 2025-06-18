#!/usr/bin/env python3
"""
PlantUMLMCP 서버 실행 스크립트

Claude Desktop과 연동하기 위한 MCP 서버를 시작합니다.
백엔드 API 서버와 프론트엔드 개발 서버도 함께 시작합니다.
"""

import sys
import os
import asyncio
import logging
import subprocess
import threading
import time
import signal
from pathlib import Path

# 프로젝트 루트 디렉토리 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 환경 변수 설정
os.environ.setdefault("MCP_SERVER_NAME", "PlantUMLMCP")
os.environ.setdefault("MCP_SERVER_VERSION", "2.0.0")
os.environ.setdefault("MCP_LOG_LEVEL", "ERROR")  # 로그 레벨을 ERROR로 설정
os.environ.setdefault("MCP_AI_ENABLED", "true")
os.environ.setdefault("MCP_PROTOCOL_VERSION", "2024-11-05")

# 모든 로깅을 완전히 비활성화
logging.disable(logging.CRITICAL)

# Rich 로깅도 비활성화 (FastMCP에서 사용)
os.environ["RICH_CONSOLE_FORCE_TERMINAL"] = "false"
os.environ["PYTHONUNBUFFERED"] = "0"

# 전역 프로세스 저장
backend_process = None
frontend_process = None

def start_backend_server():
    """백엔드 서버 시작"""
    global backend_process
    try:
        # 포트 8101 확인 및 정리 (개선된 버전)
        import socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex(('127.0.0.1', 8101))
            if result == 0:  # 포트가 사용 중
                print("⚠️  포트 8101이 이미 사용 중입니다. 기존 프로세스를 정리합니다...", file=sys.stderr)
                try:
                    # lsof로 정확한 PID 찾기
                    lsof_result = subprocess.run(['lsof', '-ti', ':8101'], 
                                               capture_output=True, text=True)
                    if lsof_result.returncode == 0:
                        pids = lsof_result.stdout.strip().split('\n')
                        for pid in pids:
                            if pid.strip():
                                # 우아한 종료 시도
                                subprocess.run(['kill', '-TERM', pid.strip()], 
                                             capture_output=True)
                        time.sleep(3)  # 종료 대기
                        
                        # 여전히 실행 중인 프로세스 강제 종료
                        for pid in pids:
                            if pid.strip():
                                subprocess.run(['kill', '-KILL', pid.strip()], 
                                             capture_output=True)
                    else:
                        # 패턴 매칭으로 프로세스 찾기
                        subprocess.run(['pkill', '-TERM', '-f', 'python.*main.py'], 
                                     capture_output=True, timeout=5)
                        time.sleep(2)
                        subprocess.run(['pkill', '-KILL', '-f', 'python.*main.py'], 
                                     capture_output=True, timeout=5)
                except:
                    pass
        
        backend_script = project_root / "backend" / "main.py"
        venv_python = project_root / "venv" / "bin" / "python"
        
        if not venv_python.exists():
            venv_python = project_root / "venv" / "Scripts" / "python.exe"  # Windows
        
        if not venv_python.exists():
            venv_python = "python3"  # 시스템 Python 사용
        
        backend_process = subprocess.Popen(
            [str(venv_python), str(backend_script)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            cwd=str(project_root / "backend")
        )
        
        # 서버 시작 대기
        time.sleep(3)
        
        if backend_process.poll() is None:
            print(f"✅ Backend server started (PID: {backend_process.pid}) on http://127.0.0.1:8101", file=sys.stderr)
        else:
            print("❌ Backend server failed to start", file=sys.stderr)
            
    except Exception as e:
        print(f"❌ Backend server error: {e}", file=sys.stderr)

def start_frontend_server():
    """프론트엔드 개발 서버 시작"""
    global frontend_process
    try:
        frontend_dir = project_root / "frontend"
        
        if not frontend_dir.exists():
            print("❌ Frontend directory not found", file=sys.stderr)
            return
        
        frontend_process = subprocess.Popen(
            ["npm", "run", "dev"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            cwd=str(frontend_dir)
        )
        
        # 서버 시작 대기
        time.sleep(5)
        
        if frontend_process.poll() is None:
            print(f"✅ Frontend server started (PID: {frontend_process.pid}) on http://localhost:5173", file=sys.stderr)
        else:
            print("❌ Frontend server failed to start", file=sys.stderr)
            
    except Exception as e:
        print(f"❌ Frontend server error: {e}", file=sys.stderr)

def cleanup_processes():
    """프로세스 정리"""
    global backend_process, frontend_process
    
    if backend_process and backend_process.poll() is None:
        try:
            backend_process.terminate()
            backend_process.wait(timeout=5)
        except:
            backend_process.kill()
    
    if frontend_process and frontend_process.poll() is None:
        try:
            frontend_process.terminate()
            frontend_process.wait(timeout=5)
        except:
            frontend_process.kill()

def signal_handler(signum, frame):
    """시그널 핸들러"""
    cleanup_processes()
    sys.exit(0)

def main():
    """메인 함수"""
    try:
        # 시그널 핸들러 등록
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        # 모든 로거를 파일로 리다이렉션
        log_file = project_root / "mcp_server.log"
        
        # 기본 로깅 설정을 파일로만
        logging.basicConfig(
            level=logging.CRITICAL,  # 최소한의 로그만
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, mode='w'),
            ]
        )
        
        # Rich, FastMCP 로거들도 파일로 리다이렉션
        for logger_name in ["FastMCP", "rich", "mcp_server"]:
            logger = logging.getLogger(logger_name)
            logger.handlers = []
            logger.addHandler(logging.FileHandler(log_file, mode='a'))
            logger.setLevel(logging.CRITICAL)
            logger.propagate = False
        
        # 백엔드 서버 시작 (별도 스레드)
        backend_thread = threading.Thread(target=start_backend_server, daemon=True)
        backend_thread.start()
        
        # 프론트엔드 서버 시작 (별도 스레드)
        frontend_thread = threading.Thread(target=start_frontend_server, daemon=True)
        frontend_thread.start()
        
        # 서버들이 시작될 때까지 대기
        time.sleep(8)
        
        print("🚀 PlantUMLMCP integrated server started:", file=sys.stderr)
        print("   • MCP Server: stdio protocol", file=sys.stderr)
        print("   • Backend API: http://127.0.0.1:8101", file=sys.stderr)
        print("   • Frontend UI: http://localhost:5173", file=sys.stderr)
        
        from mcp_server.server import create_server
        
        # 서버 초기화
        async def init_server():
            server = await create_server()
            await server.initialize()
            return server
        
        server = asyncio.run(init_server())
        server.is_running = True
        
        # FastMCP 서버 실행
        server.mcp.run(transport="stdio")
        
    except KeyboardInterrupt:
        pass  # 조용히 종료
    except Exception:
        pass  # 오류도 조용히 처리
    finally:
        cleanup_processes()

if __name__ == "__main__":
    main()
