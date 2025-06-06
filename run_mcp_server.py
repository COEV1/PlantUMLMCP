#!/usr/bin/env python3
"""
PlantUMLMCP 서버 실행 스크립트

Claude Desktop과 연동하기 위한 MCP 서버를 시작합니다.
"""

import sys
import os
import asyncio
import logging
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

def main():
    """메인 함수"""
    try:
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

if __name__ == "__main__":
    main()
