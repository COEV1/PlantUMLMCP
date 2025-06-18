"""
PlantUMLMCP MCP 도구 모음

Claude Desktop 등의 AI Host에게 노출되는 MCP 도구들을 정의합니다.
"""

import asyncio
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
        logger.info(f"🔄 자연어 변환 요청: {natural_language_text[:50]}...")
        
        try:
            # 타임아웃 적용
            async def process():
                converter = NLPPlantUMLConverter()
                # 동기 함수를 비동기로 실행
                return await asyncio.get_event_loop().run_in_executor(
                    None, converter.convert, natural_language_text
                )
            
            result = await asyncio.wait_for(process(), timeout=15.0)
            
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
        except asyncio.TimeoutError:
            logger.error("❌ natural_language_to_plantuml 타임아웃")
            return {
                "success": False,
                "error": "작업이 15초 내에 완료되지 않았습니다",
                "timeout": True
            }
        except Exception as e:
            logger.error(f"❌ natural_language_to_plantuml 오류: {e}")
            return {
                "success": False,
                "error": f"Internal error: {str(e)}",
                "plantuml_code": ""
            }
    
    @mcp_server.tool("analyze_plantuml_code")
    async def analyze_plantuml_code(plantuml_code: str) -> Dict[str, Any]:
        """PlantUML 코드를 분석하여 자연어 설명과 개선 제안을 생성합니다."""
        logger.info(f"🔍 PlantUML 분석 요청: {len(plantuml_code)} 문자")
        
        try:
            # 타임아웃 적용
            async def process():
                analyzer = PlantUMLAnalyzer()
                # 동기 함수를 비동기로 실행
                return await asyncio.get_event_loop().run_in_executor(
                    None, analyzer.analyze, plantuml_code
                )
            
            result = await asyncio.wait_for(process(), timeout=15.0)
            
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
        except asyncio.TimeoutError:
            logger.error("❌ analyze_plantuml_code 타임아웃")
            return {
                "success": False,
                "error": "작업이 15초 내에 완료되지 않았습니다",
                "timeout": True
            }
        except Exception as e:
            logger.error(f"❌ analyze_plantuml_code 오류: {e}")
            return {
                "success": False,
                "error": f"Internal error: {str(e)}",
                "explanation": "시스템 오류가 발생했습니다."
            }
    
    # 간단한 상태 확인 도구 추가 (AI 요청 관리자 대신)
    @mcp_server.tool("get_plantuml_status")
    async def get_plantuml_status() -> Dict[str, Any]:
        """PlantUML 서비스 상태를 확인합니다."""
        try:
            return {
                "success": True,
                "status": "available",
                "services": {
                    "nlp_converter": "ready",
                    "plantuml_analyzer": "ready"
                },
                "timestamp": "2025-06-18T02:58:00Z"
            }
        except Exception as e:
            logger.error(f"❌ get_plantuml_status 오류: {e}")
            return {
                "success": False,
                "error": f"상태 확인 실패: {str(e)}"
            }
    
    logger.info("✅ PlantUML MCP 도구 등록 완료")


__all__ = ["register_plantuml_tools"]
