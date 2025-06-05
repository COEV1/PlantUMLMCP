"""
PlantUMLMCP MCP 도구 모음

Claude Desktop 등의 AI Host에게 노출되는 MCP 도구들을 정의합니다.
"""

from typing import Dict, Any, List, Optional
import logging
from .nlp_processor import NLPPlantUMLConverter
from .plantuml_analyzer import PlantUMLAnalyzer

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
    
    @mcp_server.tool("analyze_plantuml_code")
    async def analyze_plantuml_code(plantuml_code: str) -> Dict[str, Any]:
        """PlantUML 코드를 분석하여 자연어 설명과 개선 제안을 생성합니다."""
        try:
            analyzer = PlantUMLAnalyzer()
            result = analyzer.analyze(plantuml_code)
            
            if result["success"]:
                return {
                    "success": True,
                    "diagram_type": result["diagram_type"],
                    "explanation": result["explanation"],
                    "quality_score": result["quality"]["score"],
                    "suggestions": result["quality"]["suggestions"]
                }
            else:
                return {
                    "success": False,
                    "error": result.get("error", "Unknown error"),
                    "explanation": "분석할 수 없습니다."
                }
        except Exception as e:
            return {
                "success": False,
                "error": f"Internal error: {str(e)}",
                "explanation": "시스템 오류가 발생했습니다."
            }
    
    logger.info("✅ PlantUML MCP 도구 등록 완료")


__all__ = ["register_plantuml_tools"]
