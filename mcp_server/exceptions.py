"""
PlantUMLMCP 예외 처리

MCP 서버에서 사용하는 커스텀 예외 클래스들을 정의합니다.
"""

from typing import Optional, Any, Dict


class PlantUMLMCPError(Exception):
    """
    PlantUMLMCP 기본 예외 클래스
    
    모든 PlantUMLMCP 관련 예외의 베이스 클래스입니다.
    """
    
    def __init__(self, message: str, error_code: Optional[str] = None, details: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.message = message
        self.error_code = error_code or "GENERAL_ERROR"
        self.details = details or {}
    
    def to_dict(self) -> Dict[str, Any]:
        """예외 정보를 딕셔너리로 변환"""
        return {
            "error_type": self.__class__.__name__,
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details
        }


class MCPConnectionError(PlantUMLMCPError):
    """MCP 연결 관련 예외"""
    
    def __init__(self, message: str = "MCP 연결 오류", **kwargs):
        super().__init__(message, error_code="MCP_CONNECTION_ERROR", **kwargs)


class MCPToolError(PlantUMLMCPError):
    """MCP 도구 실행 관련 예외"""
    
    def __init__(self, message: str = "MCP 도구 실행 오류", **kwargs):
        super().__init__(message, error_code="MCP_TOOL_ERROR", **kwargs)


class MCPResourceError(PlantUMLMCPError):
    """MCP 리소스 접근 관련 예외"""
    
    def __init__(self, message: str = "MCP 리소스 접근 오류", **kwargs):
        super().__init__(message, error_code="MCP_RESOURCE_ERROR", **kwargs)


class PlantUMLRenderError(PlantUMLMCPError):
    """PlantUML 렌더링 관련 예외"""
    
    def __init__(self, message: str = "PlantUML 렌더링 오류", **kwargs):
        super().__init__(message, error_code="PLANTUML_RENDER_ERROR", **kwargs)


class FileSystemError(PlantUMLMCPError):
    """파일 시스템 관련 예외"""
    
    def __init__(self, message: str = "파일 시스템 오류", **kwargs):
        super().__init__(message, error_code="FILESYSTEM_ERROR", **kwargs)


class ValidationError(PlantUMLMCPError):
    """데이터 검증 관련 예외"""
    
    def __init__(self, message: str = "데이터 검증 오류", **kwargs):
        super().__init__(message, error_code="VALIDATION_ERROR", **kwargs)


class AIConnectionError(PlantUMLMCPError):
    """AI 연동 관련 예외"""
    
    def __init__(self, message: str = "AI 연결 오류", **kwargs):
        super().__init__(message, error_code="AI_CONNECTION_ERROR", **kwargs)


class ConfigurationError(PlantUMLMCPError):
    """설정 관련 예외"""
    
    def __init__(self, message: str = "설정 오류", **kwargs):
        super().__init__(message, error_code="CONFIGURATION_ERROR", **kwargs)
