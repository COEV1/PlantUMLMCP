from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any
import logging
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

try:
    from mcp_server.ai_request_manager import AIRequestManager
    AI_MANAGER_AVAILABLE = True
except ImportError as e:
    logging.warning(f"AI Manager 모듈을 로드할 수 없습니다: {e}")
    AI_MANAGER_AVAILABLE = False

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/ai", tags=["AI"])
ai_manager = None

class AIRequest(BaseModel):
    type: str
    prompt: str
    context: Optional[str] = ""
    options: Optional[Dict[str, Any]] = {}

def get_ai_manager():
    global ai_manager
    if not AI_MANAGER_AVAILABLE:
        raise HTTPException(status_code=503, detail="AI 서비스를 사용할 수 없습니다.")
    if ai_manager is None:
        try:
            ai_manager = AIRequestManager()
            logger.info("AI 관리자 초기화 완료")
        except Exception as e:
            logger.error(f"AI 관리자 초기화 실패: {e}")
            raise HTTPException(status_code=503, detail=f"AI 서비스 초기화 실패: {str(e)}")
    return ai_manager

@router.get("/health")
async def health_check():
    try:
        if not AI_MANAGER_AVAILABLE:
            return {"status": "error", "connected": False, "message": "AI Manager 사용 불가"}
        manager = get_ai_manager()
        stats = manager.get_stats()
        return {"status": "ok", "connected": True, "message": "AI 서비스 정상", "stats": stats}
    except Exception as e:
        return {"status": "error", "connected": False, "error": str(e)}

@router.post("/request")
async def submit_ai_request(request: AIRequest):
    """AI 요청 제출"""
    try:
        manager = get_ai_manager()
        
        # AI 요청 제출
        result = await manager.submit_request(
            request_type=request.type,
            prompt=request.prompt,
            context=request.context,
            priority=request.options.get('priority', 'normal'),
            timeout=request.options.get('timeout', 30)
        )
        
        return {
            "request_id": result.get('request_id'),
            "status": "submitted",
            "message": "AI 요청이 제출되었습니다."
        }
        
    except Exception as e:
        logger.error(f"AI 요청 제출 실패: {e}")
        raise HTTPException(status_code=500, detail=f"AI 요청 실패: {str(e)}")

@router.get("/request/{request_id}/status")
async def get_request_status(request_id: str):
    """AI 요청 상태 확인"""
    try:
        manager = get_ai_manager()
        result = await manager.get_request_status(request_id)
        
        if result is None:
            raise HTTPException(status_code=404, detail="요청을 찾을 수 없습니다.")
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"AI 요청 상태 확인 실패: {e}")
        raise HTTPException(status_code=500, detail=f"상태 확인 실패: {str(e)}")

@router.get("/manager/stats")
async def get_manager_stats():
    """AI 관리자 통계 조회"""
    try:
        manager = get_ai_manager()
        stats = manager.get_stats()
        return stats
        
    except Exception as e:
        logger.error(f"AI 관리자 통계 조회 실패: {e}")
        raise HTTPException(status_code=500, detail=f"통계 조회 실패: {str(e)}")
