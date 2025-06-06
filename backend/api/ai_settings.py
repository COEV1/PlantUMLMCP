"""
AI 설정 관리 API 엔드포인트
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
import logging
import os
import sys

# 프로젝트 루트 경로 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from backend.models import (
    AISettingsModel,
    AISettingsCreate,
    AISettingsUpdate,
    AISettingsResponse,
    AIConnectionStatus,
    AIProvider,
    AIModel,
    ai_settings_storage,
    get_model_list_by_provider,
    validate_api_key_format
)

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/ai/settings", tags=["AI Settings"])


def get_settings_storage():
    """AI 설정 저장소 의존성"""
    return ai_settings_storage


@router.get("/", response_model=AISettingsResponse)
async def get_ai_settings(storage=Depends(get_settings_storage)):
    """현재 AI 설정 조회"""
    try:
        settings = storage.load_settings()
        
        # API 키 제외한 응답 생성
        response = AISettingsResponse(
            provider=settings.provider,
            model=settings.model,
            has_api_key=bool(settings.api_key_encrypted),
            connection_mode=settings.connection_mode,
            timeout=settings.timeout,
            max_retries=settings.max_retries,
            mcp_server_url=settings.mcp_server_url,
            mcp_enabled=settings.mcp_enabled,
            temperature=settings.temperature,
            max_tokens=settings.max_tokens,
            show_ai_suggestions=settings.show_ai_suggestions,
            auto_apply_suggestions=settings.auto_apply_suggestions,
            realtime_collaboration=settings.realtime_collaboration,
            created_at=settings.created_at,
            updated_at=settings.updated_at
        )
        
        logger.info(f"AI 설정 조회 성공: {settings.provider}/{settings.model}")
        return response
        
    except Exception as e:
        logger.error(f"AI 설정 조회 실패: {e}")
        raise HTTPException(status_code=500, detail=f"설정 조회 실패: {str(e)}")


@router.post("/", response_model=AISettingsResponse)
async def create_ai_settings(
    settings_data: AISettingsCreate,
    storage=Depends(get_settings_storage)
):
    """새 AI 설정 생성"""
    try:
        # API 키 형식 검증
        if settings_data.api_key:
            if not validate_api_key_format(settings_data.provider, settings_data.api_key):
                raise HTTPException(
                    status_code=400,
                    detail=f"잘못된 API 키 형식입니다. {settings_data.provider} 제공업체의 형식을 확인해주세요."
                )
        
        # 설정 모델 생성
        settings = AISettingsModel(
            provider=settings_data.provider,
            model=settings_data.model,
            connection_mode=settings_data.connection_mode,
            timeout=settings_data.timeout,
            max_retries=settings_data.max_retries,
            mcp_server_url=settings_data.mcp_server_url,
            mcp_enabled=settings_data.mcp_enabled,
            temperature=settings_data.temperature,
            max_tokens=settings_data.max_tokens,
            show_ai_suggestions=settings_data.show_ai_suggestions,
            auto_apply_suggestions=settings_data.auto_apply_suggestions,
            realtime_collaboration=settings_data.realtime_collaboration
        )
        
        # API 키 암호화 및 저장
        success = storage.encrypt_and_save_api_key(settings, settings_data.api_key or "")
        if not success:
            raise HTTPException(status_code=500, detail="설정 저장에 실패했습니다.")
        
        # 응답 생성
        response = AISettingsResponse(
            provider=settings.provider,
            model=settings.model,
            has_api_key=bool(settings_data.api_key),
            connection_mode=settings.connection_mode,
            timeout=settings.timeout,
            max_retries=settings.max_retries,
            mcp_server_url=settings.mcp_server_url,
            mcp_enabled=settings.mcp_enabled,
            temperature=settings.temperature,
            max_tokens=settings.max_tokens,
            show_ai_suggestions=settings.show_ai_suggestions,
            auto_apply_suggestions=settings.auto_apply_suggestions,
            realtime_collaboration=settings.realtime_collaboration,
            created_at=settings.created_at,
            updated_at=settings.updated_at
        )
        
        logger.info(f"AI 설정 생성 성공: {settings.provider}/{settings.model}")
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"AI 설정 생성 실패: {e}")
        raise HTTPException(status_code=500, detail=f"설정 생성 실패: {str(e)}")


@router.put("/", response_model=AISettingsResponse)
async def update_ai_settings(
    settings_data: AISettingsUpdate,
    storage=Depends(get_settings_storage)
):
    """AI 설정 업데이트"""
    try:
        # 현재 설정 로드
        current_settings = storage.load_settings()
        
        # 업데이트할 필드만 적용
        update_dict = settings_data.dict(exclude_unset=True)
        
        # API 키 검증 (제공된 경우)
        if 'api_key' in update_dict and update_dict['api_key']:
            provider = update_dict.get('provider', current_settings.provider)
            if not validate_api_key_format(provider, update_dict['api_key']):
                raise HTTPException(
                    status_code=400,
                    detail=f"잘못된 API 키 형식입니다."
                )
        
        # 설정 업데이트
        for field, value in update_dict.items():
            if field != 'api_key':  # API 키는 별도 처리
                setattr(current_settings, field, value)
        
        # API 키가 제공된 경우 암호화하여 저장
        if 'api_key' in update_dict:
            success = storage.encrypt_and_save_api_key(current_settings, update_dict['api_key'])
        else:
            success = storage.save_settings(current_settings)
        
        if not success:
            raise HTTPException(status_code=500, detail="설정 업데이트에 실패했습니다.")
        
        # 응답 생성
        response = AISettingsResponse(
            provider=current_settings.provider,
            model=current_settings.model,
            has_api_key=bool(current_settings.api_key_encrypted),
            connection_mode=current_settings.connection_mode,
            timeout=current_settings.timeout,
            max_retries=current_settings.max_retries,
            mcp_server_url=current_settings.mcp_server_url,
            mcp_enabled=current_settings.mcp_enabled,
            temperature=current_settings.temperature,
            max_tokens=current_settings.max_tokens,
            show_ai_suggestions=current_settings.show_ai_suggestions,
            auto_apply_suggestions=current_settings.auto_apply_suggestions,
            realtime_collaboration=current_settings.realtime_collaboration,
            created_at=current_settings.created_at,
            updated_at=current_settings.updated_at
        )
        
        logger.info(f"AI 설정 업데이트 성공: {current_settings.provider}/{current_settings.model}")
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"AI 설정 업데이트 실패: {e}")
        raise HTTPException(status_code=500, detail=f"설정 업데이트 실패: {str(e)}")
