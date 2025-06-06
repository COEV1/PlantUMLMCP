"""
AI 설정 관리를 위한 데이터 모델
"""

from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field, validator
from enum import Enum
import json
import os
from datetime import datetime


class AIProvider(str, Enum):
    """지원하는 AI 제공업체"""
    ANTHROPIC = "anthropic"
    OPENAI = "openai"
    CLAUDE_DESKTOP = "claude_desktop"
    LOCAL_MODEL = "local_model"


class AIModel(str, Enum):
    """지원하는 AI 모델"""
    # Anthropic 모델
    CLAUDE_3_5_SONNET = "claude-3-5-sonnet-20241022"
    CLAUDE_3_OPUS = "claude-3-opus-20240229"
    CLAUDE_3_HAIKU = "claude-3-haiku-20240307"
    
    # OpenAI 모델
    GPT_4 = "gpt-4"
    GPT_4_TURBO = "gpt-4-turbo"
    GPT_3_5_TURBO = "gpt-3.5-turbo"
    
    # Claude Desktop (MCP)
    CLAUDE_DESKTOP_DEFAULT = "claude-desktop"
    
    # 로컬 모델
    LOCAL_LLAMA = "local-llama"


class ConnectionMode(str, Enum):
    """연결 모드"""
    AUTO = "auto"  # 자동 감지
    ONLINE = "online"  # 강제 온라인
    OFFLINE = "offline"  # 강제 오프라인


class AISettingsModel(BaseModel):
    """AI 설정 데이터 모델"""
    
    # 기본 설정
    provider: AIProvider = Field(default=AIProvider.CLAUDE_DESKTOP, description="AI 제공업체")
    model: AIModel = Field(default=AIModel.CLAUDE_DESKTOP_DEFAULT, description="사용할 AI 모델")
    
    # API 키 (암호화되어 저장)
    api_key_encrypted: Optional[str] = Field(default=None, description="암호화된 API 키")
    
    # 연결 설정
    connection_mode: ConnectionMode = Field(default=ConnectionMode.AUTO, description="연결 모드")
    timeout: int = Field(default=30, ge=5, le=300, description="API 타임아웃 (초)")
    max_retries: int = Field(default=3, ge=0, le=10, description="최대 재시도 횟수")
    
    # MCP 설정 (Claude Desktop 용)
    mcp_server_url: str = Field(default="http://localhost:8001", description="MCP 서버 URL")
    mcp_enabled: bool = Field(default=True, description="MCP 서버 사용 여부")
    
    # 고급 설정
    temperature: float = Field(default=0.7, ge=0.0, le=2.0, description="생성 온도")
    max_tokens: int = Field(default=4000, ge=100, le=8000, description="최대 토큰 수")
    
    # UI 설정
    show_ai_suggestions: bool = Field(default=True, description="AI 제안 표시")
    auto_apply_suggestions: bool = Field(default=False, description="제안 자동 적용")
    realtime_collaboration: bool = Field(default=True, description="실시간 협업")
    
    # 메타데이터
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    @validator('model')
    def validate_model_provider_match(cls, v, values):
        """모델과 제공업체가 일치하는지 검증"""
        provider = values.get('provider')
        
        model_provider_map = {
            AIProvider.ANTHROPIC: [AIModel.CLAUDE_3_5_SONNET, AIModel.CLAUDE_3_OPUS, AIModel.CLAUDE_3_HAIKU],
            AIProvider.OPENAI: [AIModel.GPT_4, AIModel.GPT_4_TURBO, AIModel.GPT_3_5_TURBO],
            AIProvider.CLAUDE_DESKTOP: [AIModel.CLAUDE_DESKTOP_DEFAULT],
            AIProvider.LOCAL_MODEL: [AIModel.LOCAL_LLAMA]
        }
        
        if provider and v not in model_provider_map.get(provider, []):
            raise ValueError(f"Model {v} is not compatible with provider {provider}")
        
        return v


class AISettingsCreate(BaseModel):
    """AI 설정 생성 요청"""
    provider: AIProvider
    model: AIModel
    api_key: Optional[str] = None  # 평문 API 키 (암호화되어 저장됨)
    connection_mode: ConnectionMode = ConnectionMode.AUTO
    timeout: int = 30
    max_retries: int = 3
    mcp_server_url: str = "http://localhost:8001"
    mcp_enabled: bool = True
    temperature: float = 0.7
    max_tokens: int = 4000
    show_ai_suggestions: bool = True
    auto_apply_suggestions: bool = False
    realtime_collaboration: bool = True


class AISettingsUpdate(BaseModel):
    """AI 설정 업데이트 요청"""
    provider: Optional[AIProvider] = None
    model: Optional[AIModel] = None
    api_key: Optional[str] = None
    connection_mode: Optional[ConnectionMode] = None
    timeout: Optional[int] = None
    max_retries: Optional[int] = None
    mcp_server_url: Optional[str] = None
    mcp_enabled: Optional[bool] = None
    temperature: Optional[float] = None
    max_tokens: Optional[int] = None
    show_ai_suggestions: Optional[bool] = None
    auto_apply_suggestions: Optional[bool] = None
    realtime_collaboration: Optional[bool] = None


class AISettingsResponse(BaseModel):
    """AI 설정 응답 (API 키 제외)"""
    provider: AIProvider
    model: AIModel
    has_api_key: bool  # API 키 존재 여부만 표시
    connection_mode: ConnectionMode
    timeout: int
    max_retries: int
    mcp_server_url: str
    mcp_enabled: bool
    temperature: float
    max_tokens: int
    show_ai_suggestions: bool
    auto_apply_suggestions: bool
    realtime_collaboration: bool
    created_at: datetime
    updated_at: datetime


class AIConnectionStatus(BaseModel):
    """AI 연결 상태"""
    is_connected: bool
    provider: AIProvider
    model: AIModel
    connection_mode: ConnectionMode
    last_check: datetime
    error_message: Optional[str] = None
    response_time_ms: Optional[float] = None
