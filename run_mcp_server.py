#!/usr/bin/env python3
"""
PlantUMLMCP 서버 실행 스크립트

Claude Desktop과 연동하기 위한 MCP 서버를 시작합니다.
이 스크립트는 Claude Desktop의 설정에서 호출됩니다.
"""

import sys
import asyncio
import logging
from pathlib import Path

# 프로젝트 루트 디렉토리를 Python 경로에 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

try:
    from mcp_server.server import PlantUMLMCPServer, main
    from mcp_server.config import MCPConfig
    from mcp_server.exceptions import PlantUMLMCPError
except ImportError as e:
    print(f"❌ 모듈 import 실패: {e}")
    print("필요한 패키지를 설치하세요: pip install -r requirements.txt")
    sys.exit(1)


if __name__ == "__main__":
    try:
        print("🚀 PlantUMLMCP 서버 시작 중...")
        print("📡 Claude Desktop 연결 대기...")
        
        # 비동기 메인 함수 실행
        asyncio.run(main())
        
    except KeyboardInterrupt:
        print("\n👋 서버가 사용자에 의해 중단되었습니다.")
    except Exception as e:
        print(f"❌ 서버 시작 실패: {e}")
        logging.error(f"서버 시작 실패: {e}", exc_info=True)
        sys.exit(1)
