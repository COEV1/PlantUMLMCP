"""
PlantUMLMCP MCP 도구 모음

Claude Desktop 등의 AI Host에게 노출되는 MCP 도구들을 정의합니다.
"""

from typing import Dict, Any, List, Optional
import logging
from .nlp_processor import NLPPlantUMLConverter

logger = logging.getLogger(__name__)


def register_plantuml_tools(mcp_server):
    """PlantUML 관련 MCP 도구들을 서버에 등록합니다."""
    logger.info("🛠️ PlantUML MCP 도구 등록 시작...")
    
    @mcp_server.tool("natural_language_to_plantuml")
    async def natural_language_to_plantuml(natural_language_text: str) -> Dict[str, Any]:
        """자연어 텍스트를 PlantUML 코드로 변환합니다."""
        try:
            converter = NLPPlantUMLConverter()
            result = converter.convert(natural_language_text)
            
            if result["success"]:
                return {
                    "success": True,
                    "plantuml_code": result["plantuml_code"],
                    "diagram_type": result["diagram_type"],
                    "confidence": result["confidence"],
                    "elements_count": result["elements_count"],
                    "relationships_count": result["relationships_count"]
                }
            else:
                return {
                    "success": False,
                    "error": result.get("error", "Unknown error"),
                    "plantuml_code": ""
                }
        except Exception as e:
            return {
                "success": False,
                "error": f"Internal error: {str(e)}",
                "plantuml_code": ""
            }
    
    logger.info("✅ PlantUML MCP 도구 등록 완료")


__all__ = ["register_plantuml_tools"]
