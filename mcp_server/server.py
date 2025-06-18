"""
PlantUMLMCP 메인 MCP 서버 구현

FastMCP 프레임워크를 사용하여 Claude Desktop과의 연동을 제공하는 MCP 서버입니다.
Phase 2의 핵심 컴포넌트로서 AI와의 협업을 위한 기본 인프라를 제공합니다.
"""

import asyncio
import logging
import sys
from typing import Dict, Any, Optional, List
from pathlib import Path
import json

# FastMCP 및 MCP 관련 import
try:
    from fastmcp import FastMCP
    from mcp.types import Tool, Resource, EmptyResult, TextContent
except ImportError as e:
    logging.error(f"❌ FastMCP 또는 MCP 라이브러리를 찾을 수 없습니다: {e}")
    logging.error("다음 명령어로 설치하세요: pip install fastmcp mcp")
    sys.exit(1)

# 내부 모듈 import
from .config import MCPConfig
from .utils import setup_logging
from .exceptions import PlantUMLMCPError
from .protocol import MCPProtocolHandler

# 로거 설정
logger = logging.getLogger(__name__)


class PlantUMLMCPServer:
    """
    PlantUMLMCP의 메인 MCP 서버 클래스
    
    FastMCP를 기반으로 Claude Desktop과의 연동을 제공하며,
    PlantUML 다이어그램 생성 및 관리 도구를 AI Host에게 노출합니다.
    """
    
    def __init__(self, config: Optional[MCPConfig] = None):
        """
        MCP 서버 초기화
        
        Args:
            config: MCP 서버 설정 (None인 경우 기본 설정 사용)
        """
        self.config = config or MCPConfig()
        self.setup_logging()
        
        # FastMCP 서버 인스턴스 생성 (타임아웃 설정 추가)
        self.mcp = FastMCP(
            name=self.config.server_name,
            version=self.config.server_version
        )
        
        # MCP 프로토콜 핸들러 생성 (Task-200에서 추가)
        self.protocol_handler = MCPProtocolHandler(
            server_name=self.config.server_name,
            server_version=self.config.server_version
        )
        
        # 서버 상태 관리
        self.is_running = False
        self.connection_count = 0
        self.tools_registered = False
        self.resources_registered = False
        
        # 초기화 완료 로그
        logger.info(f"🚀 PlantUMLMCP 서버 초기화 완료: {self.config.server_name} v{self.config.server_version}")
    
    def setup_logging(self):
        """로깅 시스템 설정"""
        setup_logging(
            level=self.config.log_level,
            log_file=self.config.log_file
        )
        logger.info("📝 로깅 시스템 초기화 완료")
    
    async def initialize(self):
        """
        MCP 서버 초기화 및 도구/리소스 등록
        
        이 메서드에서 모든 MCP 도구와 리소스를 등록합니다.
        """
        try:
            logger.info("🔧 MCP 서버 초기화 시작...")
            
            # 기본 도구 등록
            await self.register_basic_tools()
            
            # 기본 리소스 등록  
            await self.register_basic_resources()
            
            # 상태 업데이트
            self.tools_registered = True
            self.resources_registered = True
            
            logger.info("✅ MCP 서버 초기화 완료")
            
        except Exception as e:
            logger.error(f"❌ MCP 서버 초기화 실패: {e}")
            raise PlantUMLMCPError(f"서버 초기화 실패: {e}")
    
    async def register_basic_tools(self):
        """기본 MCP 도구 등록"""
        logger.info("🛠️ 기본 MCP 도구 등록 시작...")
        
        # Phase 2: PlantUML AI 연동 도구 등록
        from .tools import register_plantuml_tools
        register_plantuml_tools(self.mcp)
        
        @self.mcp.tool()
        async def get_server_info() -> Dict[str, Any]:
            """
            PlantUMLMCP 서버 정보 조회
            
            서버 상태, 버전, 설정 정보를 반환합니다.
            """
            return {
                "server_name": self.config.server_name,
                "version": self.config.server_version,
                "status": "running" if self.is_running else "stopped",
                "connections": self.connection_count,
                "tools_registered": self.tools_registered,
                "resources_registered": self.resources_registered,
                "timestamp": self.config.get_current_timestamp()
            }
        
        @self.mcp.tool()
        async def test_connection() -> Dict[str, str]:
            """
            MCP 연결 테스트
            
            Claude Desktop과의 MCP 연결이 정상적으로 작동하는지 확인합니다.
            """
            logger.info("🔍 MCP 연결 테스트 요청 수신")
            
            return {
                "status": "success",
                "message": "MCP 연결이 정상적으로 작동합니다",
                "server": self.config.server_name,
                "timestamp": self.config.get_current_timestamp()
            }
        
        @self.mcp.tool()
        async def get_supported_features() -> Dict[str, List[str]]:
            """
            지원하는 기능 목록 조회
            
            현재 MCP 서버에서 지원하는 모든 기능과 도구 목록을 반환합니다.
            """
            return {
                "tools": [
                    "get_server_info",
                    "test_connection", 
                    "get_supported_features"
                ],
                "resources": [
                    "server_status",
                    "server_config"
                ],
                "features": [
                    "plantuml_generation",
                    "diagram_rendering", 
                    "file_management",
                    "ai_collaboration"
                ],
                "planned_phase2": [
                    "natural_language_to_plantuml",
                    "plantuml_analysis_and_explanation",
                    "real_time_ai_suggestions",
                    "collaborative_editing"
                ]
            }
        
        logger.info("✅ 기본 MCP 도구 등록 완료")
    
    async def register_basic_resources(self):
        """기본 MCP 리소스 등록"""
        logger.info("📚 기본 MCP 리소스 등록 시작...")
        
        @self.mcp.resource("server://status")
        async def get_server_status() -> str:
            """
            서버 상태 리소스
            
            현재 서버의 실시간 상태 정보를 JSON 형태로 제공합니다.
            """
            status = {
                "server_name": self.config.server_name,
                "version": self.config.server_version,
                "uptime": self.config.get_uptime(),
                "is_running": self.is_running,
                "connection_count": self.connection_count,
                "memory_usage": self.config.get_memory_usage(),
                "timestamp": self.config.get_current_timestamp()
            }
            return json.dumps(status, indent=2, ensure_ascii=False)
        
        @self.mcp.resource("server://config")
        async def get_server_config() -> str:
            """
            서버 설정 리소스
            
            현재 서버의 설정 정보를 JSON 형태로 제공합니다.
            """
            config_data = {
                "server_name": self.config.server_name,
                "server_version": self.config.server_version,
                "log_level": self.config.log_level,
                "max_connections": self.config.max_connections,
                "timeout_seconds": self.config.timeout_seconds,
                "features_enabled": {
                    "plantuml_rendering": True,
                    "file_management": True,
                    "ai_collaboration": True,
                    "real_time_sync": True
                }
            }
            return json.dumps(config_data, indent=2, ensure_ascii=False)
        
        logger.info("✅ 기본 MCP 리소스 등록 완료")
    
    async def start(self):
        """
        MCP 서버 시작
        
        초기화 후 서버를 시작하고 Claude Desktop의 연결을 대기합니다.
        """
        try:
            # 초기화 실행
            await self.initialize()
            
            # 서버 상태 업데이트
            self.is_running = True
            
            logger.info("🚀 PlantUMLMCP 서버 시작됨")
            logger.info(f"📡 Claude Desktop 연결 대기 중... (모드: {self.config.transport})")
            
            # FastMCP 서버 실행 (STDIO 모드)
            self.mcp.run(transport="stdio")
            
        except KeyboardInterrupt:
            logger.info("⏹️ 사용자에 의한 서버 종료 요청")
            await self.stop()
        except Exception as e:
            logger.error(f"❌ 서버 시작 실패: {e}")
            raise PlantUMLMCPError(f"서버 시작 실패: {e}")
    
    async def stop(self):
        """
        MCP 서버 중지
        
        모든 연결을 정리하고 서버를 안전하게 종료합니다.
        """
        logger.info("⏹️ MCP 서버 종료 시작...")
        
        try:
            # 서버 상태 업데이트
            self.is_running = False
            self.connection_count = 0
            
            logger.info("✅ MCP 서버 종료 완료")
            
        except Exception as e:
            logger.error(f"❌ 서버 종료 중 오류: {e}")
    
    def get_mcp_instance(self):
        """
        FastMCP 인스턴스 반환
        
        외부 모듈에서 MCP 서버 인스턴스에 접근할 때 사용합니다.
        
        Returns:
            FastMCP: FastMCP 서버 인스턴스
        """
        return self.mcp
    
    async def health_check(self) -> Dict[str, Any]:
        """
        서버 헬스 체크
        
        서버의 현재 상태와 성능 지표를 반환합니다.
        
        Returns:
            Dict[str, Any]: 헬스 체크 결과
        """
        return {
            "status": "healthy" if self.is_running else "unhealthy",
            "server_name": self.config.server_name,
            "version": self.config.server_version,
            "uptime": self.config.get_uptime(),
            "connections": self.connection_count,
            "memory_usage": self.config.get_memory_usage(),
            "tools_count": len(self.mcp._tools) if hasattr(self.mcp, '_tools') else 0,
            "resources_count": len(self.mcp._resources) if hasattr(self.mcp, '_resources') else 0,
            "timestamp": self.config.get_current_timestamp()
        }


# 편의를 위한 전역 함수
async def create_server(config: Optional[MCPConfig] = None) -> PlantUMLMCPServer:
    """
    PlantUMLMCP 서버 생성 헬퍼 함수
    
    Args:
        config: 서버 설정 (None인 경우 기본 설정 사용)
    
    Returns:
        PlantUMLMCPServer: 초기화된 서버 인스턴스
    """
    server = PlantUMLMCPServer(config)
    await server.initialize()
    return server


# 메인 실행 함수
async def main():
    """
    MCP 서버 메인 실행 함수
    
    직접 실행 시 사용되는 엔트리 포인트입니다.
    """
    try:
        # 서버 생성 및 시작
        server = await create_server()
        await server.start()
        
    except KeyboardInterrupt:
        logger.info("👋 서버가 사용자에 의해 종료되었습니다")
    except Exception as e:
        logger.error(f"❌ 서버 실행 중 오류 발생: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # 직접 실행 시 메인 함수 실행
    asyncio.run(main())
