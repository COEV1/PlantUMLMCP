"""
로컬 파일 시스템 연동 API 엔드포인트
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from services.file_service import FileService
import logging

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/local-files", tags=["Local File System"])

# Pydantic 모델 정의
class CreateProjectRequest(BaseModel):
    name: str
    description: str = ""

class SaveFileRequest(BaseModel):
    project_id: str
    file_path: str
    content: str

class FilePathRequest(BaseModel):
    project_id: str
    file_path: str

class SwitchProjectRequest(BaseModel):
    project_id: str

# FileService 의존성
def get_file_service():
    return FileService()

@router.post("/workspace/initialize")
async def initialize_workspace(
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """워크스페이스 초기화"""
    try:
        result = await file_service.initialize_workspace()
        
        if result["status"] == "error":
            raise HTTPException(status_code=500, detail=result["message"])
        
        logger.info(f"워크스페이스 초기화 완료: {result['workspace_path']}")
        return result
    except Exception as e:
        logger.error(f"워크스페이스 초기화 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"워크스페이스 초기화 실패: {str(e)}")

@router.post("/projects")
async def create_project(
    request: CreateProjectRequest,
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """새 프로젝트 생성"""
    try:
        result = await file_service.create_project(request.name, request.description)
        
        if result["status"] == "error":
            raise HTTPException(status_code=400, detail=result["message"])
        
        logger.info(f"프로젝트 생성 완료: {request.name}")
        return result
    except Exception as e:
        logger.error(f"프로젝트 생성 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"프로젝트 생성 실패: {str(e)}")

@router.get("/projects")
async def list_projects(
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """프로젝트 목록 조회"""
    try:
        result = await file_service.list_projects()
        
        if result["status"] == "error":
            raise HTTPException(status_code=500, detail=result["message"])
        
        return result
    except Exception as e:
        logger.error(f"프로젝트 목록 조회 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"프로젝트 목록 조회 실패: {str(e)}")

@router.post("/projects/switch")
async def switch_project(
    request: SwitchProjectRequest,
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """현재 프로젝트 변경"""
    try:
        result = await file_service.switch_project(request.project_id)
        
        if result["status"] == "error":
            raise HTTPException(status_code=404, detail=result["message"])
        
        logger.info(f"프로젝트 변경 완료: {request.project_id}")
        return result
    except Exception as e:
        logger.error(f"프로젝트 변경 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"프로젝트 변경 실패: {str(e)}")

@router.get("/projects/{project_id}/files")
async def list_project_files(
    project_id: str,
    path: Optional[str] = "",
    file_service: FileService = Depends(get_file_service)
) -> List[Dict[str, Any]]:
    """프로젝트 내 파일 목록 조회"""
    try:
        files = await file_service.list_project_files(project_id, path)
        return files
    except Exception as e:
        logger.error(f"파일 목록 조회 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"파일 목록 조회 실패: {str(e)}")

@router.get("/projects/{project_id}/files/content")
async def read_project_file(
    project_id: str,
    file_path: str,
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """프로젝트 파일 읽기"""
    try:
        result = await file_service.read_project_file(project_id, file_path)
        
        if result["status"] == "error":
            raise HTTPException(status_code=404, detail=result["message"])
        
        return result
    except Exception as e:
        logger.error(f"파일 읽기 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"파일 읽기 실패: {str(e)}")

@router.post("/projects/{project_id}/files/save")
async def save_project_file(
    project_id: str,
    request: SaveFileRequest,
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """프로젝트 파일 저장"""
    try:
        # request에서 project_id가 다시 전달되는 경우를 처리
        target_project_id = request.project_id if hasattr(request, 'project_id') else project_id
        
        result = await file_service.save_project_file(
            target_project_id, 
            request.file_path, 
            request.content
        )
        
        if result["status"] == "error":
            raise HTTPException(status_code=400, detail=result["message"])
        
        logger.info(f"파일 저장 완료: {request.file_path}")
        return result
    except Exception as e:
        logger.error(f"파일 저장 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"파일 저장 실패: {str(e)}")

@router.delete("/projects/{project_id}/files")
async def delete_project_file(
    project_id: str,
    file_path: str,
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """프로젝트 파일 삭제"""
    try:
        result = await file_service.delete_project_file(project_id, file_path)
        
        if result["status"] == "error":
            raise HTTPException(status_code=404, detail=result["message"])
        
        logger.info(f"파일 삭제 완료: {file_path}")
        return result
    except Exception as e:
        logger.error(f"파일 삭제 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"파일 삭제 실패: {str(e)}")

@router.post("/projects/{project_id}/files/backup")
async def create_file_backup(
    project_id: str,
    request: FilePathRequest,
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """파일 백업 생성"""
    try:
        backup_filename = await file_service.create_file_backup(
            request.project_id, 
            request.file_path
        )
        
        return {
            "status": "success",
            "backup_filename": backup_filename,
            "message": f"백업 파일 생성 완료: {backup_filename}"
        }
    except Exception as e:
        logger.error(f"백업 생성 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"백업 생성 실패: {str(e)}")

@router.get("/workspace/status")
async def get_workspace_status(
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """워크스페이스 상태 조회"""
    try:
        projects_data = await file_service.load_projects()
        
        # 워크스페이스 통계 계산
        total_projects = len(projects_data["projects"])
        total_files = 0
        total_size = 0
        
        for project in projects_data["projects"]:
            files = await file_service.list_project_files(project["id"])
            project_files = [f for f in files if f.get("is_file")]
            total_files += len(project_files)
            total_size += sum(f.get("size", 0) for f in project_files)
        
        return {
            "status": "success",
            "workspace_path": str(file_service.workspace_dir),
            "total_projects": total_projects,
            "total_files": total_files,
            "total_size_bytes": total_size,
            "total_size_mb": round(total_size / (1024 * 1024), 2),
            "current_project": projects_data.get("current_project"),
            "projects": projects_data["projects"]
        }
    except Exception as e:
        logger.error(f"워크스페이스 상태 조회 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"워크스페이스 상태 조회 실패: {str(e)}")

@router.get("/projects/{project_id}/statistics")
async def get_project_statistics(
    project_id: str,
    file_service: FileService = Depends(get_file_service)
) -> Dict[str, Any]:
    """프로젝트 통계 정보"""
    try:
        files = await file_service.list_project_files(project_id)
        
        # 통계 계산
        total_files = len([f for f in files if f.get("is_file")])
        total_directories = len([f for f in files if f.get("is_directory")])
        total_size = sum(f.get("size", 0) for f in files if f.get("is_file"))
        
        plantuml_files = [f for f in files if f.get("is_plantuml")]
        diagram_types = {}
        
        for file_info in plantuml_files:
            diagram_type = file_info.get("diagram_type", "unknown")
            diagram_types[diagram_type] = diagram_types.get(diagram_type, 0) + 1
        
        return {
            "status": "success",
            "project_id": project_id,
            "total_files": total_files,
            "total_directories": total_directories,
            "total_size_bytes": total_size,
            "total_size_kb": round(total_size / 1024, 2),
            "plantuml_files": len(plantuml_files),
            "diagram_types": diagram_types,
            "recent_files": sorted(
                [f for f in files if f.get("is_file")], 
                key=lambda x: x.get("modified", ""), 
                reverse=True
            )[:5]
        }
    except Exception as e:
        logger.error(f"프로젝트 통계 조회 실패: {str(e)}")
        raise HTTPException(status_code=500, detail=f"프로젝트 통계 조회 실패: {str(e)}")

# 헬스체크 엔드포인트
@router.get("/health")
async def health_check():
    """API 헬스체크"""
    return {
        "status": "healthy",
        "service": "Local File System API",
        "timestamp": "2025-06-02T00:00:00Z"
    }
