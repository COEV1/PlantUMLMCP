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
os.environ.setdefault("MCP_SERVER_VERSION", "2.0.1")
os.environ.setdefault("MCP_LOG_LEVEL", "INFO")  # 로그 레벨을 INFO로 변경
os.environ.setdefault("MCP_AI_ENABLED", "true")
os.environ.setdefault("MCP_PROTOCOL_VERSION", "2024-11-05")
os.environ.setdefault("MCP_TIMEOUT", "20")  # 타임아웃 설정 추가

# MCP STDIO 모드를 위한 로깅 설정 - 파일로만 출력
log_file = project_root / "mcp_server.log"

# 표준 출력/에러를 완전히 제거 (STDIO 프로토콜 보호)
import sys
if os.environ.get("MCP_ONLY", "false").lower() == "true":
    # STDERR를 /dev/null로 리다이렉션 (macOS/Linux)
    sys.stderr = open('/dev/null', 'w')

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(name)s] [%(levelname)s] %(message)s',
    handlers=[logging.FileHandler(log_file, mode='a', encoding='utf-8')]
)

# 전역 프로세스 저장
backend_process = None
frontend_process = None

def start_backend_server():
    """백엔드 서버 시작"""
    global backend_process
    logger = logging.getLogger(__name__)
    try:
        # 포트 8101 확인 및 정리 (개선된 버전)
        import socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex(('127.0.0.1', 8101))
            if result == 0:  # 포트가 사용 중
                logger.warning("⚠️  포트 8101이 이미 사용 중입니다. 기존 프로세스를 정리합니다...")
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
            logger.info(f"✅ Backend server started (PID: {backend_process.pid}) on http://127.0.0.1:8101")
        else:
            logger.error("❌ Backend server failed to start")
            
    except Exception as e:
        logger.error(f"❌ Backend server error: {e}")

def start_frontend_server():
    """프론트엔드 개발 서버 시작"""
    global frontend_process
    logger = logging.getLogger(__name__)
    try:
        frontend_dir = project_root / "frontend"
        
        if not frontend_dir.exists():
            logger.error("❌ Frontend directory not found")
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
            logger.info(f"✅ Frontend server started (PID: {frontend_process.pid}) on http://localhost:5173")
        else:
            logger.error("❌ Frontend server failed to start")
            
    except Exception as e:
        logger.error(f"❌ Frontend server error: {e}")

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
        
        # 로그 설정 간소화
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        
        # MCP 전용 모드 체크 (환경변수로 제어)
        mcp_only = os.environ.get("MCP_ONLY", "false").lower() == "true"
        
        if not mcp_only:
            # 백엔드 서버 시작 (별도 스레드)
            backend_thread = threading.Thread(target=start_backend_server, daemon=True)
            backend_thread.start()
            
            # 프론트엔드 서버 시작 (별도 스레드)
            frontend_thread = threading.Thread(target=start_frontend_server, daemon=True)
            frontend_thread.start()
            
            # 서버들이 시작될 때까지 대기
            time.sleep(8)
            
            logger.info("🚀 PlantUMLMCP integrated server started:")
            logger.info("   • MCP Server: stdio protocol")
            logger.info("   • Backend API: http://127.0.0.1:8101")  
            logger.info("   • Frontend UI: http://localhost:5173")
        else:
            logger.info("🚀 PlantUMLMCP MCP server only mode")
        
        from mcp_server.server import create_server
        
        # 서버 초기화 with timeout
        async def init_server():
            try:
                server = await asyncio.wait_for(create_server(), timeout=30)
                await asyncio.wait_for(server.initialize(), timeout=30)
                return server
            except asyncio.TimeoutError:
                logger.error("❌ 서버 초기화 타임아웃")
                raise
        
        server = asyncio.run(init_server())
        server.is_running = True
        
        # FastMCP 서버 실행
        server.mcp.run(transport="stdio")
        
    except KeyboardInterrupt:
        logger.info("⏹️ 서버 종료")
    except Exception as e:
        logger.error(f"❌ 서버 오류: {e}")
        import traceback
        logger.error(traceback.format_exc())
    finally:
        cleanup_processes()

if __name__ == "__main__":
    main()
