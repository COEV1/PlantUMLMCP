"""
PlantUML 관련 API 엔드포인트
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from services.plantuml_service import PlantUMLService

router = APIRouter(prefix="/api/plantuml", tags=["plantuml"])

# 요청/응답 모델
class PlantUMLRequest(BaseModel):
    code: str
    format: Optional[str] = "svg"  # svg, png, txt

class PlantUMLResponse(BaseModel):
    success: bool
    data: Optional[str] = None
    error: Optional[str] = None
    format: str


@router.get("/test")
async def test_plantuml():
    """PlantUML 엔진 테스트"""
    try:
        test_code = """
@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml
        """.strip()
        
        service = PlantUMLService()
        is_ready = await service.test_engine()
        
        return {
            "status": "success" if is_ready else "error",
            "message": "PlantUML engine is ready" if is_ready else "PlantUML engine not available",
            "test_code": test_code,
            "engine_ready": is_ready
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PlantUML test failed: {str(e)}")


@router.post("/render", response_model=PlantUMLResponse)
async def render_plantuml(request: PlantUMLRequest):
    """PlantUML 코드를 다이어그램으로 렌더링"""
    try:
        service = PlantUMLService()
        
        # 지원하는 형식 확인
        supported_formats = ["svg", "png", "txt"]
        if request.format not in supported_formats:
            raise HTTPException(
                status_code=400, 
                detail=f"Unsupported format: {request.format}. Supported: {supported_formats}"
            )
        
        # 렌더링 실행
        result = await service.render(request.code, request.format)
        
        return PlantUMLResponse(
            success=True,
            data=result,
            format=request.format
        )
        
    except Exception as e:
        return PlantUMLResponse(
            success=False,
            error=str(e),
            format=request.format
        )


@router.post("/validate")
async def validate_plantuml(request: PlantUMLRequest):
    """PlantUML 코드 문법 검증"""
    try:
        service = PlantUMLService()
        is_valid, errors = await service.validate(request.code)
        
        return {
            "valid": is_valid,
            "errors": errors if errors else [],
            "code": request.code
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Validation failed: {str(e)}")


@router.get("/formats")
async def get_supported_formats():
    """지원하는 출력 형식 목록"""
    return {
        "formats": [
            {"name": "svg", "description": "Scalable Vector Graphics", "mime_type": "image/svg+xml"},
            {"name": "png", "description": "Portable Network Graphics", "mime_type": "image/png"},
            {"name": "txt", "description": "ASCII Art", "mime_type": "text/plain"}
        ]
    }


@router.get("/engine/status")
async def get_engine_status():
    """PlantUML 엔진 상태 정보"""
    try:
        service = PlantUMLService()
        status = service.get_engine_status()
        
        return {
            "status": "success",
            "engine_info": status,
            "test_result": await service.test_engine()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"엔진 상태 확인 실패: {str(e)}")


@router.post("/engine/mode")
async def set_engine_mode(offline: bool = False):
    """PlantUML 엔진 모드 설정 (온라인/오프라인)"""
    try:
        service = PlantUMLService()
        
        if offline and not service.is_offline_capable():
            return {
                "success": False,
                "message": "오프라인 모드를 사용할 수 없습니다. Java와 PlantUML JAR이 필요합니다.",
                "recommendations": {
                    "install_java": "Java 설치: brew install openjdk",
                    "download_jar": "POST /api/plantuml/engine/download-jar 엔드포인트 사용"
                }
            }
        
        await service.set_offline_mode(offline)
        
        return {
            "success": True,
            "mode": "offline" if offline else "online",
            "message": f"엔진 모드가 {'오프라인' if offline else '온라인'}으로 설정되었습니다."
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"모드 설정 실패: {str(e)}")


@router.post("/engine/download-jar")
async def download_plantuml_jar():
    """PlantUML JAR 파일 다운로드 (오프라인 모드 준비)"""
    try:
        service = PlantUMLService()
        success = await service.download_plantuml_jar()
        
        if success:
            return {
                "success": True,
                "message": "PlantUML JAR 파일이 성공적으로 다운로드되었습니다.",
                "jar_path": str(service.plantuml_jar_path),
                "offline_capable": service.is_offline_capable()
            }
        else:
            return {
                "success": False,
                "message": "PlantUML JAR 다운로드에 실패했습니다.",
                "error": "네트워크 연결을 확인하고 다시 시도해주세요."
            }
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"JAR 다운로드 실패: {str(e)}")


@router.get("/engine/formats")
async def get_supported_formats():
    """지원하는 출력 형식 목록 (개선된 버전)"""
    service = PlantUMLService()
    formats = service.get_supported_formats()
    
    return {
        "formats": [
            {
                "name": "svg", 
                "description": "Scalable Vector Graphics", 
                "mime_type": "image/svg+xml",
                "offline_support": True,
                "recommended": True
            },
            {
                "name": "png", 
                "description": "Portable Network Graphics", 
                "mime_type": "image/png",
                "offline_support": True,
                "recommended": False
            },
            {
                "name": "txt", 
                "description": "ASCII Art", 
                "mime_type": "text/plain",
                "offline_support": True,
                "recommended": False
            }
        ],
        "default_format": "svg",
        "engine_status": service.get_engine_status()
    }



@router.post("/export")
async def export_diagram(request: PlantUMLRequest):
    """다이어그램 내보내기 - 파일 다운로드 준비"""
    try:
        service = PlantUMLService()
        
        # 지원하는 형식 확인
        supported_formats = ["svg", "png", "txt"]
        if request.format not in supported_formats:
            raise HTTPException(
                status_code=400, 
                detail=f"Unsupported export format: {request.format}. Supported: {supported_formats}"
            )
        
        # 렌더링 실행
        result = await service.render(request.code, request.format)
        
        from datetime import datetime
        
        return {
            "success": True,
            "data": result,
            "format": request.format,
            "size": len(result) if result else 0,
            "timestamp": datetime.now().isoformat(),
            "mime_type": _get_mime_type(request.format)
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "format": request.format
        }


def _get_mime_type(format: str) -> str:
    """형식에 따른 MIME 타입 반환"""
    mime_types = {
        "svg": "image/svg+xml",
        "png": "image/png",
        "txt": "text/plain",
        "pdf": "application/pdf"
    }
    return mime_types.get(format, "application/octet-stream")
