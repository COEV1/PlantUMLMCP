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
