"""
PlantUMLMCP MCP 도구 모음

Claude Desktop 등의 AI Host에게 노출되는 MCP 도구들을 정의합니다.
Phase 2에서 AI 연동 도구들이 추가될 예정입니다.
"""

from typing import Dict, Any, List, Optional
import logging

logger = logging.getLogger(__name__)


def register_plantuml_tools(mcp_server):
    """
    PlantUML 관련 MCP 도구들을 서버에 등록합니다.
    
    Args:
        mcp_server: FastMCP 서버 인스턴스
    """
    logger.info("🛠️ PlantUML MCP 도구 등록 시작...")
    
    # Phase 2에서 구현될 도구들의 플레이스홀더
    # - natural_language_to_plantuml
    # - analyze_plantuml_code  
    # - suggest_improvements
    # - real_time_collaboration
    
    logger.info("✅ PlantUML MCP 도구 등록 완료")


# Phase 2에서 구현될 도구들
__all__ = [
    "register_plantuml_tools",
]
