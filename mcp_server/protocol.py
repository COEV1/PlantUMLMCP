"""
PlantUMLMCP MCP 프로토콜 핸들러

실제 MCP 표준 프로토콜을 구현하여 Claude Desktop과의 양방향 통신을 제공합니다.
JSON-RPC 2.0 기반 메시지 교환, 상태 관리, 에러 처리를 포함합니다.
"""

import asyncio
import json
import logging
from typing import Dict, Any, List, Optional, Union, Callable
from dataclasses import dataclass, asdict
from enum import Enum
import uuid
import traceback

logger = logging.getLogger(__name__)


class MCPMessageType(Enum):
    """MCP 메시지 타입 정의"""
    REQUEST = "request"
    RESPONSE = "response" 
    NOTIFICATION = "notification"


class MCPErrorCode(Enum):
    """MCP 에러 코드 (JSON-RPC 2.0 표준 기반)"""
    PARSE_ERROR = -32700
    INVALID_REQUEST = -32600
    METHOD_NOT_FOUND = -32601
    INVALID_PARAMS = -32602
    INTERNAL_ERROR = -32603
    
    # MCP 전용 에러 코드
    INITIALIZATION_ERROR = -32000
    TOOL_EXECUTION_ERROR = -32001
    RESOURCE_ACCESS_ERROR = -32002
    PERMISSION_DENIED = -32003


@dataclass
class MCPMessage:
    """MCP 메시지 기본 구조"""
    jsonrpc: str = "2.0"
    id: Optional[Union[str, int]] = None
    method: Optional[str] = None
    params: Optional[Dict[str, Any]] = None
    result: Optional[Any] = None
    error: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """딕셔너리로 변환 (None 값 제외)"""
        result = {}
        for key, value in asdict(self).items():
            if value is not None:
                result[key] = value
        return result


@dataclass
class MCPError:
    """MCP 에러 구조"""
    code: int
    message: str
    data: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        result = {"code": self.code, "message": self.message}
        if self.data:
            result["data"] = self.data
        return result


@dataclass
class MCPCapabilities:
    """MCP 서버 역량 정의"""
    experimental: Optional[Dict[str, Any]] = None
    logging: Optional[Dict[str, Any]] = None
    prompts: Optional[Dict[str, Any]] = None
    resources: Optional[Dict[str, Any]] = None
    tools: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {k: v for k, v in asdict(self).items() if v is not None}


class MCPProtocolHandler:
    """
    MCP 프로토콜 핸들러
    
    JSON-RPC 2.0 기반 MCP 프로토콜을 구현하여 Claude Desktop과 통신합니다.
    """
    
    def __init__(self, server_name: str = "PlantUMLMCP", server_version: str = "2.0.0"):
        self.server_name = server_name
        self.server_version = server_version
        self.is_initialized = False
        self.client_capabilities = None
        self.request_handlers: Dict[str, Callable] = {}
        self.notification_handlers: Dict[str, Callable] = {}
        
        # 기본 핸들러 등록
        self._register_default_handlers()
        
        logger.info(f"🔧 MCP 프로토콜 핸들러 초기화: {server_name} v{server_version}")
    
    def _register_default_handlers(self):
        """기본 MCP 메시지 핸들러 등록"""
        
        # 초기화 핸들러
        self.request_handlers["initialize"] = self._handle_initialize
        self.notification_handlers["initialized"] = self._handle_initialized
        
        # 서버 정보 핸들러
        self.request_handlers["server/info"] = self._handle_server_info
        
        # 도구 관련 핸들러
        self.request_handlers["tools/list"] = self._handle_tools_list
        self.request_handlers["tools/call"] = self._handle_tools_call
        
        # 리소스 관련 핸들러
        self.request_handlers["resources/list"] = self._handle_resources_list
        self.request_handlers["resources/read"] = self._handle_resources_read
        
        # 프롬프트 관련 핸들러
        self.request_handlers["prompts/list"] = self._handle_prompts_list
        self.request_handlers["prompts/get"] = self._handle_prompts_get
        
        # 로깅 핸들러
        self.notification_handlers["notifications/message"] = self._handle_notification_message
        
        logger.debug(f"📝 기본 핸들러 등록 완료: {len(self.request_handlers)} 요청, {len(self.notification_handlers)} 알림")
    
    async def handle_message(self, message_data: str) -> Optional[str]:
        """
        MCP 메시지 처리 메인 함수
        
        Args:
            message_data: JSON-RPC 메시지 문자열
            
        Returns:
            응답 메시지 JSON 문자열 (알림인 경우 None)
        """
        try:
            # JSON 파싱
            raw_message = json.loads(message_data)
            logger.debug(f"📨 MCP 메시지 수신: {raw_message.get('method', 'response')}")
            
            # 메시지 유효성 검증
            if not self._validate_message(raw_message):
                error_response = self._create_error_response(
                    None, MCPErrorCode.INVALID_REQUEST, "잘못된 메시지 형식"
                )
                return json.dumps(error_response.to_dict())
            
            # 메시지 타입 결정
            if "method" in raw_message:
                if "id" in raw_message:
                    # Request 메시지
                    return await self._handle_request(raw_message)
                else:
                    # Notification 메시지
                    await self._handle_notification(raw_message)
                    return None
            else:
                # Response 메시지 (클라이언트 응답)
                await self._handle_response(raw_message)
                return None
                
        except json.JSONDecodeError as e:
            logger.error(f"❌ JSON 파싱 오류: {e}")
            error_response = self._create_error_response(
                None, MCPErrorCode.PARSE_ERROR, f"JSON 파싱 실패: {e}"
            )
            return json.dumps(error_response.to_dict())
            
        except Exception as e:
            logger.error(f"❌ 메시지 처리 오류: {e}")
            error_response = self._create_error_response(
                raw_message.get("id"), MCPErrorCode.INTERNAL_ERROR, f"내부 오류: {e}"
            )
            return json.dumps(error_response.to_dict())
    
    async def _handle_request(self, message: Dict[str, Any]) -> str:
        """Request 메시지 처리"""
        method = message.get("method")
        message_id = message.get("id")
        params = message.get("params", {})
        
        try:
            if method in self.request_handlers:
                # 핸들러 실행
                result = await self.request_handlers[method](params)
                
                # 성공 응답 생성
                response = MCPMessage(
                    id=message_id,
                    result=result
                )
                logger.debug(f"✅ Request 처리 완료: {method}")
                return json.dumps(response.to_dict())
                
            else:
                # 메서드를 찾을 수 없음
                error_response = self._create_error_response(
                    message_id, MCPErrorCode.METHOD_NOT_FOUND, f"알 수 없는 메서드: {method}"
                )
                return json.dumps(error_response.to_dict())
                
        except Exception as e:
            logger.error(f"❌ Request 처리 오류: {e}")
            error_response = self._create_error_response(
                message_id, MCPErrorCode.INTERNAL_ERROR, f"메서드 실행 오류: {e}",
                {"traceback": traceback.format_exc()}
            )
            return json.dumps(error_response.to_dict())
    
    async def _handle_notification(self, message: Dict[str, Any]):
        """Notification 메시지 처리"""
        method = message.get("method")
        params = message.get("params", {})
        
        try:
            if method in self.notification_handlers:
                await self.notification_handlers[method](params)
                logger.debug(f"✅ Notification 처리 완료: {method}")
            else:
                logger.warning(f"⚠️ 알 수 없는 Notification: {method}")
                
        except Exception as e:
            logger.error(f"❌ Notification 처리 오류: {e}")
    
    async def _handle_response(self, message: Dict[str, Any]):
        """Response 메시지 처리 (향후 클라이언트 요청 시 사용)"""
        message_id = message.get("id")
        result = message.get("result")
        error = message.get("error")
        
        if error:
            logger.warning(f"⚠️ 클라이언트 에러 응답: {error}")
        else:
            logger.debug(f"📨 클라이언트 응답 수신: {message_id}")
    
    # === MCP 표준 메시지 핸들러 구현 ===
    
    async def _handle_initialize(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """초기화 요청 처리"""
        logger.info("🚀 MCP 초기화 요청 수신")
        
        # 클라이언트 정보 저장
        self.client_capabilities = params.get("capabilities", {})
        client_info = params.get("clientInfo", {})
        
        logger.info(f"📱 클라이언트 정보: {client_info.get('name', 'Unknown')} v{client_info.get('version', 'Unknown')}")
        
        # 서버 역량 정의
        capabilities = MCPCapabilities(
            tools={"listChanged": True},
            resources={"subscribe": True, "listChanged": True},
            prompts={"listChanged": True},
            logging={}
        )
        
        return {
            "protocolVersion": "2024-11-05",
            "capabilities": capabilities.to_dict(),
            "serverInfo": {
                "name": self.server_name,
                "version": self.server_version,
                "description": "PlantUML Model Communication Platform - AI 연동 다이어그램 생성 도구"
            },
            "instructions": "PlantUMLMCP에 연결되었습니다. PlantUML 다이어그램 생성 및 AI 협업 기능을 사용할 수 있습니다."
        }
    
    async def _handle_initialized(self, params: Dict[str, Any]):
        """초기화 완료 알림 처리"""
        self.is_initialized = True
        logger.info("✅ MCP 초기화 완료 - Claude Desktop 연결 확립")
    
    async def _handle_server_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """서버 정보 요청 처리"""
        return {
            "name": self.server_name,
            "version": self.server_version,
            "description": "PlantUML Model Communication Platform",
            "homepage": "https://github.com/foxywolf-hub/PlantUMLMCP",
            "capabilities": {
                "plantuml_generation": True,
                "diagram_rendering": True,
                "ai_collaboration": True,
                "file_management": True
            },
            "status": "running" if self.is_initialized else "initializing"
        }
    
    async def _handle_tools_list(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """도구 목록 요청 처리"""
        tools = [
            {
                "name": "get_server_info", 
                "description": "PlantUMLMCP 서버 정보 조회",
                "inputSchema": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            },
            {
                "name": "test_connection",
                "description": "MCP 연결 테스트",
                "inputSchema": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            },
            {
                "name": "get_supported_features",
                "description": "지원하는 기능 목록 조회", 
                "inputSchema": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        ]
        
        return {"tools": tools}
    
    async def _handle_tools_call(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """도구 호출 요청 처리"""
        tool_name = params.get("name")
        arguments = params.get("arguments", {})
        
        logger.info(f"🛠️ 도구 호출: {tool_name}")
        
        # 실제 도구 실행은 서버 인스턴스에 위임
        # 여기서는 기본 응답만 반환
        if tool_name == "test_connection":
            return {
                "content": [
                    {
                        "type": "text",
                        "text": "MCP 연결이 정상적으로 작동합니다!"
                    }
                ]
            }
        elif tool_name == "get_server_info":
            return {
                "content": [
                    {
                        "type": "text", 
                        "text": json.dumps({
                            "server": self.server_name,
                            "version": self.server_version,
                            "status": "running"
                        }, indent=2, ensure_ascii=False)
                    }
                ]
            }
        else:
            raise Exception(f"알 수 없는 도구: {tool_name}")
    
    async def _handle_resources_list(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """리소스 목록 요청 처리"""
        resources = [
            {
                "uri": "server://status",
                "name": "서버 상태",
                "description": "실시간 서버 상태 정보",
                "mimeType": "application/json"
            },
            {
                "uri": "server://config", 
                "name": "서버 설정",
                "description": "서버 설정 정보",
                "mimeType": "application/json"
            }
        ]
        
        return {"resources": resources}
    
    async def _handle_resources_read(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """리소스 읽기 요청 처리"""
        uri = params.get("uri")
        
        if uri == "server://status":
            content = {
                "server": self.server_name,
                "version": self.server_version,
                "initialized": self.is_initialized,
                "timestamp": "2025-06-05T23:30:00Z"
            }
        elif uri == "server://config":
            content = {
                "name": self.server_name,
                "version": self.server_version,
                "capabilities": ["tools", "resources", "prompts"]
            }
        else:
            raise Exception(f"알 수 없는 리소스: {uri}")
        
        return {
            "contents": [
                {
                    "uri": uri,
                    "mimeType": "application/json",
                    "text": json.dumps(content, indent=2, ensure_ascii=False)
                }
            ]
        }
    
    async def _handle_prompts_list(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """프롬프트 목록 요청 처리"""
        prompts = [
            {
                "name": "plantuml_generation",
                "description": "PlantUML 다이어그램 생성 프롬프트",
                "arguments": [
                    {
                        "name": "description",
                        "description": "생성할 다이어그램 설명",
                        "required": True
                    }
                ]
            }
        ]
        
        return {"prompts": prompts}
    
    async def _handle_prompts_get(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """프롬프트 가져오기 요청 처리"""
        name = params.get("name")
        arguments = params.get("arguments", {})
        
        if name == "plantuml_generation":
            description = arguments.get("description", "시스템 아키텍처")
            return {
                "messages": [
                    {
                        "role": "user",
                        "content": {
                            "type": "text",
                            "text": f"다음 설명에 맞는 PlantUML 다이어그램을 생성해주세요: {description}"
                        }
                    }
                ]
            }
        else:
            raise Exception(f"알 수 없는 프롬프트: {name}")
    
    async def _handle_notification_message(self, params: Dict[str, Any]):
        """로그 메시지 알림 처리"""
        level = params.get("level", "info")
        message = params.get("message", "")
        logger.log(getattr(logging, level.upper(), logging.INFO), f"📤 MCP 알림: {message}")
    
    # === 유틸리티 메서드 ===
    
    def _validate_message(self, message: Dict[str, Any]) -> bool:
        """메시지 유효성 검증"""
        # JSON-RPC 2.0 기본 검증
        if message.get("jsonrpc") != "2.0":
            return False
        
        # Request/Notification은 method 필수
        if "method" in message:
            if not isinstance(message["method"], str):
                return False
        
        return True
    
    def _create_error_response(self, message_id: Any, error_code: MCPErrorCode, 
                             message: str, data: Optional[Dict[str, Any]] = None) -> MCPMessage:
        """에러 응답 생성"""
        error = MCPError(
            code=error_code.value,
            message=message,
            data=data
        )
        
        return MCPMessage(
            id=message_id,
            error=error.to_dict()
        )
    
    def generate_request_id(self) -> str:
        """요청 ID 생성"""
        return str(uuid.uuid4())
    
    async def create_notification(self, method: str, params: Optional[Dict[str, Any]] = None) -> str:
        """알림 메시지 생성"""
        notification = MCPMessage(
            method=method,
            params=params
        )
        return json.dumps(notification.to_dict())
    
    async def create_request(self, method: str, params: Optional[Dict[str, Any]] = None) -> str:
        """요청 메시지 생성"""
        request = MCPMessage(
            id=self.generate_request_id(),
            method=method,
            params=params
        )
        return json.dumps(request.to_dict())
    
    def get_connection_status(self) -> Dict[str, Any]:
        """연결 상태 반환"""
        return {
            "initialized": self.is_initialized,
            "server_name": self.server_name,
            "server_version": self.server_version,
            "client_capabilities": self.client_capabilities,
            "handlers_count": {
                "requests": len(self.request_handlers),
                "notifications": len(self.notification_handlers)
            }
        }
