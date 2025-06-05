"""
PlantUMLMCP MCP 리소스 모음

Claude Desktop 등의 AI Host에게 노출되는 MCP 리소스들을 정의합니다.
Phase 2에서 AI 연동 리소스들이 추가될 예정입니다.
"""

from typing import Dict, Any, List, Optional
import logging

logger = logging.getLogger(__name__)


def register_plantuml_resources(mcp_server):
    """
    PlantUML 관련 MCP 리소스들을 서버에 등록합니다.
    
    Args:
        mcp_server: FastMCP 서버 인스턴스
    """
    logger.info("📚 PlantUML MCP 리소스 등록 시작...")
    
    # Phase 2에서 구현될 리소스들의 플레이스홀더
    # - plantuml_templates
    # - diagram_examples
    # - syntax_reference
    # - ai_suggestions
    
    logger.info("✅ PlantUML MCP 리소스 등록 완료")


# Phase 2에서 구현될 리소스들
__all__ = [
    "register_plantuml_resources",
]
