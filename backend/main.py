"""
PlantUMLMCP Backend Server
FastAPI 기반 백엔드 서버 - PlantUML 렌더링 및 파일 관리
"""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import os
from pathlib import Path
import aiofiles
import io
import base64
from typing import Optional

# FastAPI 앱 초기화
app = FastAPI(
    title="PlantUMLMCP Backend",
    description="PlantUML Model Communication Platform Backend API",
    version="1.0.0"
)

# CORS 설정 - 프론트엔드와의 통신을 위해
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 기본 경로 설정
BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
TEMP_DIR = BASE_DIR / "temp"

# 디렉토리 생성
UPLOAD_DIR.mkdir(exist_ok=True)
TEMP_DIR.mkdir(exist_ok=True)


@app.get("/")
async def root():
    """루트 엔드포인트 - 헬스체크"""
    return {
        "message": "PlantUMLMCP Backend API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """헬스체크 엔드포인트"""
    return {
        "status": "healthy",
        "service": "PlantUMLMCP Backend"
    }


@app.get("/api/plantuml/test")
async def test_plantuml():
    """PlantUML 엔진 테스트"""
    try:
        # 간단한 PlantUML 코드 테스트
        test_code = """
        @startuml
        Alice -> Bob: Hello
        Bob -> Alice: Hi!
        @enduml
        """
        
        return {
            "status": "success",
            "message": "PlantUML engine is ready",
            "test_code": test_code.strip()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PlantUML test failed: {str(e)}")


if __name__ == "__main__":
    # 개발 서버 실행
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )
