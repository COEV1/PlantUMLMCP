"""
API 라우터 초기화 파일
"""

from api.plantuml import router as plantuml_router
from api.files import router as files_router
from api.health import router as health_router

__all__ = ["plantuml_router", "files_router", "health_router"]
