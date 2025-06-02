"""
헬스체크 및 상태 확인 API
"""

from fastapi import APIRouter
from config import settings

router = APIRouter(prefix="/api", tags=["health"])


@router.get("/")
async def root():
    """루트 엔드포인트 - API 정보"""
    return {
        "message": f"{settings.APP_NAME} API",
        "version": settings.VERSION,
        "status": "running",
        "docs": "/docs"
    }


@router.get("/health")
async def health_check():
    """헬스체크 엔드포인트"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.VERSION
    }


@router.get("/version")
async def get_version():
    """버전 정보"""
    return {
        "app_name": settings.APP_NAME,
        "version": settings.VERSION,
        "debug": settings.DEBUG
    }
