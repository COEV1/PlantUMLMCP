"""
AI 설정 유틸리티 API 엔드포인트
"""

from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
import logging
import os
import sys

# 프로젝트 루트 경로 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from backend.models import (
    AIProvider,
    AIModel,
    ConnectionMode,
    AIConnectionStatus,
    get_model_list_by_provider,
    validate_api_key_format
)

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/ai/settings", tags=["AI Settings Utils"])


@router.get("/providers", response_model=List[str])
async def get_ai_providers():
    """지원되는 AI 제공업체 목록 조회"""
    try:
        providers = [provider.value for provider in AIProvider]
        logger.info(f"AI 제공업체 목록 조회: {len(providers)}개")
        return providers
    except Exception as e:
        logger.error(f"AI 제공업체 목록 조회 실패: {e}")
        raise HTTPException(status_code=500, detail=f"제공업체 목록 조회 실패: {str(e)}")


@router.get("/providers/{provider}/models", response_model=List[str])
async def get_models_by_provider(provider: str):
    """특정 제공업체의 사용 가능한 모델 목록 조회"""
    try:
        # 제공업체 검증
        try:
            ai_provider = AIProvider(provider)
        except ValueError:
            raise HTTPException(status_code=400, detail=f"지원되지 않는 제공업체입니다: {provider}")
        
        models = get_model_list_by_provider(ai_provider)
        model_values = [model.value for model in models]
        
        logger.info(f"{provider} 모델 목록 조회: {len(model_values)}개")
        return model_values
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"모델 목록 조회 실패: {e}")
        raise HTTPException(status_code=500, detail=f"모델 목록 조회 실패: {str(e)}")


@router.get("/connection-modes", response_model=List[str])
async def get_connection_modes():
    """지원되는 연결 모드 목록 조회"""
    try:
        modes = [mode.value for mode in ConnectionMode]
        logger.info(f"연결 모드 목록 조회: {len(modes)}개")
        return modes
    except Exception as e:
        logger.error(f"연결 모드 목록 조회 실패: {e}")
        raise HTTPException(status_code=500, detail=f"연결 모드 목록 조회 실패: {str(e)}")


@router.post("/validate-api-key")
async def validate_api_key(provider: str, api_key: str):
    """API 키 형식 검증"""
    try:
        # 제공업체 검증
        try:
            ai_provider = AIProvider(provider)
        except ValueError:
            raise HTTPException(status_code=400, detail=f"지원되지 않는 제공업체입니다: {provider}")
        
        is_valid = validate_api_key_format(ai_provider, api_key)
        
        return {
            "valid": is_valid,
            "provider": provider,
            "message": "유효한 API 키 형식입니다." if is_valid else "잘못된 API 키 형식입니다."
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"API 키 검증 실패: {e}")
        raise HTTPException(status_code=500, detail=f"API 키 검증 실패: {str(e)}")


@router.delete("/", response_model=Dict[str, Any])
async def reset_ai_settings():
    """AI 설정 초기화 (기본값으로 재설정)"""
    try:
        from backend.models import ai_settings_storage, get_default_settings
        
        # 기본 설정으로 재설정
        default_settings = get_default_settings()
        success = ai_settings_storage.save_settings(default_settings)
        
        if not success:
            raise HTTPException(status_code=500, detail="설정 초기화에 실패했습니다.")
        
        logger.info("AI 설정 초기화 완료")
        return {
            "success": True,
            "message": "AI 설정이 기본값으로 초기화되었습니다.",
            "provider": default_settings.provider.value,
            "model": default_settings.model.value
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"AI 설정 초기화 실패: {e}")
        raise HTTPException(status_code=500, detail=f"설정 초기화 실패: {str(e)}")
