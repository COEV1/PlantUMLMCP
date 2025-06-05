"""
PlantUMLMCP MCP 도구 모음

Claude Desktop 등의 AI Host에게 노출되는 MCP 도구들을 정의합니다.
"""

from typing import Dict, Any, List, Optional
import logging
from .nlp_processor import NLPPlantUMLConverter
from .plantuml_analyzer import PlantUMLAnalyzer
from .ai_request_manager import get_ai_request_manager, RequestPriority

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
                    "quality_score": result["quality_score"],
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
    
    # AI 요청 관리 도구들
    @mcp_server.tool("submit_ai_request")
    async def submit_ai_request(tool_name: str, parameters: dict, priority: str = "normal") -> Dict[str, Any]:
        """AI 요청을 비동기 큐에 제출합니다."""
        try:
            manager = await get_ai_request_manager()
            
            # 우선순위 변환
            priority_map = {
                "low": RequestPriority.LOW,
                "normal": RequestPriority.NORMAL,
                "high": RequestPriority.HIGH,
                "urgent": RequestPriority.URGENT
            }
            req_priority = priority_map.get(priority.lower(), RequestPriority.NORMAL)
            
            # 요청 제출
            request_id = await manager.submit_request(
                tool_name=tool_name,
                parameters=parameters,
                priority=req_priority
            )
            
            return {
                "success": True,
                "request_id": request_id,
                "status": "submitted",
                "priority": priority
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"요청 제출 실패: {str(e)}"
            }
    
    @mcp_server.tool("get_request_status")
    async def get_request_status(request_id: str) -> Dict[str, Any]:
        """AI 요청 상태를 조회합니다."""
        try:
            manager = await get_ai_request_manager()
            request = await manager.get_request_result(request_id)
            
            if not request:
                return {
                    "success": False,
                    "error": "요청을 찾을 수 없습니다"
                }
            
            return {
                "success": True,
                "request": request.to_dict()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"상태 조회 실패: {str(e)}"
            }
    
    @mcp_server.tool("get_ai_manager_stats")
    async def get_ai_manager_stats() -> Dict[str, Any]:
        """AI 요청 관리자 통계를 조회합니다."""
        try:
            manager = await get_ai_request_manager()
            stats = await manager.get_statistics()
            health = await manager.health_check()
            
            return {
                "success": True,
                "statistics": stats,
                "health": health
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"통계 조회 실패: {str(e)}"
            }
    
    logger.info("✅ AI 요청 관리 도구 등록 완료")
    logger.info("✅ PlantUML MCP 도구 등록 완료")


__all__ = ["register_plantuml_tools"]
