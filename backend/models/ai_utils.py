"""
AI 설정 관련 유틸리티 함수들
"""

from typing import List
from .ai_settings import AIProvider, AIModel, AISettingsModel


def get_default_settings() -> AISettingsModel:
    """기본 AI 설정 반환"""
    return AISettingsModel()


def get_model_list_by_provider(provider: AIProvider) -> List[AIModel]:
    """제공업체별 사용 가능한 모델 목록"""
    model_map = {
        AIProvider.ANTHROPIC: [
            AIModel.CLAUDE_3_5_SONNET,
            AIModel.CLAUDE_3_OPUS,
            AIModel.CLAUDE_3_HAIKU
        ],
        AIProvider.OPENAI: [
            AIModel.GPT_4,
            AIModel.GPT_4_TURBO,
            AIModel.GPT_3_5_TURBO
        ],
        AIProvider.CLAUDE_DESKTOP: [
            AIModel.CLAUDE_DESKTOP_DEFAULT
        ],
        AIProvider.LOCAL_MODEL: [
            AIModel.LOCAL_LLAMA
        ]
    }
    return model_map.get(provider, [])


def validate_api_key_format(provider: AIProvider, api_key: str) -> bool:
    """API 키 형식 검증"""
    if not api_key:
        return provider == AIProvider.CLAUDE_DESKTOP
    
    if provider == AIProvider.ANTHROPIC:
        return api_key.startswith("sk-ant-")
    elif provider == AIProvider.OPENAI:
        return api_key.startswith("sk-")
    else:
        return True
