"""
PlantUMLMCP MCP Server Package

Model Context Protocol (MCP) 서버 구현을 위한 패키지입니다.
Claude Desktop 등의 AI Host와 연동하여 PlantUML 다이어그램 생성 및 관리를 지원합니다.
"""

__version__ = "2.0.0"
__author__ = "Foxywolf & Claude Sonnet 4"
__description__ = "PlantUML Model Communication Platform - AI 연동 MCP 서버"

from .server import PlantUMLMCPServer
from .tools import *
from .resources import *

__all__ = [
    "PlantUMLMCPServer",
    "register_plantuml_tools",
    "register_plantuml_resources",
]
