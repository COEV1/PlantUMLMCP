"""
FastAPI 서버 설정 파일
"""

import os
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """애플리케이션 설정"""
    
    # 서버 설정
    APP_NAME: str = "PlantUMLMCP Backend"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # 서버 호스트/포트
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    
    # CORS 설정
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5173",  # Vite 기본 포트
        "http://127.0.0.1:5173"
    ]
    
    # 파일 업로드 설정
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS: List[str] = [".puml", ".plantuml", ".txt"]
    
    # PlantUML 설정
    PLANTUML_JAR_PATH: str = ""  # PlantUML JAR 파일 경로 (자동 감지)
    PLANTUML_TIMEOUT: int = 30  # 렌더링 타임아웃 (초)
    
    class Config:
        env_file = ".env"


# 설정 인스턴스 생성
settings = Settings()
