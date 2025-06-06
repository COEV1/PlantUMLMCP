"""
PlantUMLMCP Backend Server
FastAPI 기반 백엔드 서버 - PlantUML 렌더링 및 파일 관리
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn
from pathlib import Path
import sys

# 백엔드 디렉토리를 Python 경로에 추가
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from config import settings
from api.health import router as health_router
from api.plantuml import router as plantuml_router
from api.files import router as files_router
from api.local_file_api import router as local_files_router
from api.ai import router as ai_router
from api.ai_settings import router as ai_settings_router
from api.ai_settings_utils import router as ai_settings_utils_router
from api.templates import router as templates_router

# FastAPI 앱 초기화
app = FastAPI(
    title=settings.APP_NAME,
    description="PlantUML Model Communication Platform Backend API",
    version=settings.VERSION,
    debug=settings.DEBUG
)

# CORS 설정 - 프론트엔드와의 통신을 위해
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API 라우터 등록
app.include_router(health_router)
app.include_router(plantuml_router)
app.include_router(files_router)
app.include_router(local_files_router)
app.include_router(ai_router)
app.include_router(ai_settings_router)
app.include_router(ai_settings_utils_router)
app.include_router(templates_router)

# 정적 파일 서빙 (업로드된 파일들)
BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

app.mount("/static", StaticFiles(directory=str(UPLOAD_DIR)), name="static")

@app.get("/")
async def root():
    """루트 엔드포인트 - API 정보"""
    return {
        "message": f"{settings.APP_NAME} API",
        "version": settings.VERSION,
        "status": "running",
        "docs_url": "/docs",
        "redoc_url": "/redoc"
    }

def create_app() -> FastAPI:
    """앱 팩토리 함수"""
    return app

if __name__ == "__main__":
    # 개발 서버 실행
    uvicorn.run("main:app", host=settings.HOST, port=settings.PORT, 
                reload=settings.DEBUG, log_level="info")
