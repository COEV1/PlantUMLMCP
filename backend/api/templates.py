"""
템플릿 관리 API 엔드포인트
"""

from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
import logging
from ..models.template import (
    TemplateModel,
    TemplateSearchRequest,
    TemplateCreateRequest,
    TemplateUpdateRequest,
    TemplateResponse,
    TemplateListResponse,
    DiagramType,
    TemplateCategory,
    TemplateComplexity,
    generate_template_id
)
from ..models.template_storage import template_storage

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/templates", tags=["templates"])

@router.get("/", response_model=TemplateListResponse)
async def search_templates(
    query: Optional[str] = Query(None, description="검색어"),
    diagram_type: Optional[DiagramType] = Query(None, description="다이어그램 타입"),
    category: Optional[TemplateCategory] = Query(None, description="카테고리"),
    complexity: Optional[TemplateComplexity] = Query(None, description="복잡도"),
    tags: Optional[str] = Query(None, description="태그 (쉼표로 구분)"),
    author: Optional[str] = Query(None, description="작성자"),
    is_featured: Optional[bool] = Query(None, description="추천 템플릿"),
    sort_by: str = Query("usage_count", description="정렬 기준"),
    sort_order: str = Query("desc", description="정렬 순서"),
    limit: int = Query(20, ge=1, le=100, description="결과 개수"),
    offset: int = Query(0, ge=0, description="결과 시작 위치")
):
    """템플릿 검색 및 목록 조회"""
    try:
        # 태그 파싱
        tag_list = []
        if tags:
            tag_list = [tag.strip() for tag in tags.split(",") if tag.strip()]
        
        search_request = TemplateSearchRequest(
            query=query,
            diagram_type=diagram_type,
            category=category,
            complexity=complexity,
            tags=tag_list,
            author=author,
            is_featured=is_featured,
            sort_by=sort_by,
            sort_order=sort_order,
            limit=limit,
            offset=offset
        )
        
        templates, total = template_storage.search_templates(search_request)
        
        return TemplateListResponse(
            templates=templates,
            total=total,
            offset=offset,
            limit=limit,
            success=True,
            message=f"{len(templates)}개 템플릿을 찾았습니다."
        )
        
    except Exception as e:
        logger.error(f"템플릿 검색 실패: {e}")
        raise HTTPException(status_code=500, detail=f"템플릿 검색 중 오류가 발생했습니다: {str(e)}")

@router.get("/{template_id}", response_model=TemplateResponse)
async def get_template(template_id: str):
    """특정 템플릿 조회"""
    try:
        template = template_storage.get_template(template_id)
        if not template:
            raise HTTPException(status_code=404, detail="템플릿을 찾을 수 없습니다.")
        
        return TemplateResponse(
            template=template,
            success=True,
            message="템플릿을 성공적으로 조회했습니다."
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"템플릿 조회 실패: {e}")
        raise HTTPException(status_code=500, detail=f"템플릿 조회 중 오류가 발생했습니다: {str(e)}")

@router.post("/", response_model=TemplateResponse)
async def create_template(template_request: TemplateCreateRequest):
    """새 템플릿 생성"""
    try:
        # 템플릿 ID 생성
        template_id = generate_template_id(template_request.title, template_request.diagram_type)
        
        # 템플릿 모델 생성
        template = TemplateModel(
            id=template_id,
            **template_request.dict()
        )
        
        # 저장
        created_template = template_storage.create_template(template)
        
        return TemplateResponse(
            template=created_template,
            success=True,
            message="템플릿이 성공적으로 생성되었습니다."
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"템플릿 생성 실패: {e}")
        raise HTTPException(status_code=500, detail=f"템플릿 생성 중 오류가 발생했습니다: {str(e)}")

@router.put("/{template_id}", response_model=TemplateResponse)
async def update_template(template_id: str, template_request: TemplateUpdateRequest):
    """템플릿 업데이트"""
    try:
        # 기존 템플릿 확인
        existing_template = template_storage.get_template(template_id)
        if not existing_template:
            raise HTTPException(status_code=404, detail="템플릿을 찾을 수 없습니다.")
        
        # 업데이트 데이터 준비
        update_data = {}
        for field, value in template_request.dict(exclude_unset=True).items():
            if value is not None:
                update_data[field] = value
        
        # 업데이트 실행
        updated_template = template_storage.update_template(template_id, update_data)
        if not updated_template:
            raise HTTPException(status_code=404, detail="템플릿 업데이트에 실패했습니다.")
        
        return TemplateResponse(
            template=updated_template,
            success=True,
            message="템플릿이 성공적으로 업데이트되었습니다."
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"템플릿 업데이트 실패: {e}")
        raise HTTPException(status_code=500, detail=f"템플릿 업데이트 중 오류가 발생했습니다: {str(e)}")

@router.delete("/{template_id}")
async def delete_template(template_id: str):
    """템플릿 삭제"""
    try:
        # 템플릿 존재 확인
        existing_template = template_storage.get_template(template_id)
        if not existing_template:
            raise HTTPException(status_code=404, detail="템플릿을 찾을 수 없습니다.")
        
        # 삭제 실행
        success = template_storage.delete_template(template_id)
        if not success:
            raise HTTPException(status_code=500, detail="템플릿 삭제에 실패했습니다.")
        
        return {
            "success": True,
            "message": "템플릿이 성공적으로 삭제되었습니다.",
            "deleted_template_id": template_id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"템플릿 삭제 실패: {e}")
        raise HTTPException(status_code=500, detail=f"템플릿 삭제 중 오류가 발생했습니다: {str(e)}")

@router.get("/stats/overview")
async def get_template_statistics():
    """템플릿 통계 정보"""
    try:
        stats = template_storage.get_template_statistics()
        return {"success": True, "data": stats}
    except Exception as e:
        logger.error(f"통계 조회 실패: {e}")
        raise HTTPException(status_code=500, detail=f"통계 조회 중 오류가 발생했습니다: {str(e)}")
