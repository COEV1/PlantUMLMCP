"""
파일 관리 API 엔드포인트
"""

from fastapi import APIRouter, HTTPException, UploadFile, File
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
import aiofiles
import os
from pathlib import Path
from config import settings
from services.file_service import FileService

router = APIRouter(prefix="/api/files", tags=["files"])

# 응답 모델
class FileInfo(BaseModel):
    name: str
    size: int
    modified: str
    path: str
    is_file: bool

class FileListResponse(BaseModel):
    files: List[FileInfo]
    current_path: str


@router.get("/list", response_model=FileListResponse)
async def list_files(path: Optional[str] = None):
    """파일 목록 조회"""
    try:
        service = FileService()
        files = await service.list_files(path)
        
        return FileListResponse(
            files=files,
            current_path=path or "/"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list files: {str(e)}")


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """파일 업로드"""
    try:
        service = FileService()
        
        # 파일 검증
        if not service.is_allowed_file(file.filename):
            raise HTTPException(
                status_code=400,
                detail=f"File type not allowed. Allowed extensions: {settings.ALLOWED_EXTENSIONS}"
            )
        
        # 파일 크기 검증
        if file.size and file.size > settings.MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File too large. Maximum size: {settings.MAX_FILE_SIZE} bytes"
            )
        
        file_path = await service.save_uploaded_file(file)
        
        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "path": str(file_path),
            "size": file.size
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@router.get("/download/{filename}")
async def download_file(filename: str):
    """파일 다운로드"""
    try:
        service = FileService()
        file_path = await service.get_file_path(filename)
        
        if not file_path.exists():
            raise HTTPException(status_code=404, detail="File not found")
        
        return StreamingResponse(
            service.stream_file(file_path),
            media_type='application/octet-stream',
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Download failed: {str(e)}")


@router.delete("/delete/{filename}")
async def delete_file(filename: str):
    """파일 삭제"""
    try:
        service = FileService()
        success = await service.delete_file(filename)
        
        if not success:
            raise HTTPException(status_code=404, detail="File not found")
        
        return {"message": f"File {filename} deleted successfully"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Delete failed: {str(e)}")


@router.post("/upload-with-validation")
async def upload_file_with_validation(file: UploadFile = File(...)):
    """PlantUML 파일 업로드 + 문법 검증"""
    try:
        from services.plantuml_service import PlantUMLService
        
        service = FileService()
        plantuml_service = PlantUMLService()
        
        # 기본 파일 검증
        if not service.is_allowed_file(file.filename):
            raise HTTPException(
                status_code=400,
                detail=f"File type not allowed. Allowed extensions: {settings.ALLOWED_EXTENSIONS}"
            )
        
        # 파일 크기 검증
        if file.size and file.size > settings.MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File too large. Maximum size: {settings.MAX_FILE_SIZE} bytes"
            )
        
        # 파일 내용 읽기
        content = await file.read()
        content_str = content.decode('utf-8')
        
        # PlantUML 문법 검증
        is_valid, validation_error = await plantuml_service.validate(content_str)
        
        # 파일을 초기 위치로 되돌리기
        await file.seek(0)
        
        # 파일 저장
        file_path = await service.save_uploaded_file(file)
        
        # 검증 결과와 함께 응답
        response_data = {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "path": str(file_path),
            "size": file.size,
            "validation": {
                "is_valid": is_valid,
                "error": validation_error if not is_valid else None,
                "content_preview": content_str[:200] + "..." if len(content_str) > 200 else content_str
            }
        }
        
        # 유효한 파일이면 미리보기 렌더링도 시도
        if is_valid:
            try:
                rendered_svg = await plantuml_service.render(content_str, "svg")
                response_data["preview"] = {
                    "svg_length": len(rendered_svg),
                    "render_success": True
                }
            except Exception as render_error:
                response_data["preview"] = {
                    "render_success": False,
                    "render_error": str(render_error)
                }
        
        return response_data
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload with validation failed: {str(e)}")


@router.get("/content/{filename}")
async def get_file_content(filename: str):
    """파일 내용 조회 (텍스트 파일용)"""
    try:
        service = FileService()
        file_path = await service.get_file_path(filename)
        
        if not file_path.exists():
            raise HTTPException(status_code=404, detail="File not found")
        
        # 텍스트 파일만 지원
        if not service.is_allowed_file(filename):
            raise HTTPException(
                status_code=400, 
                detail="Only text files are supported for content viewing"
            )
        
        async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
            content = await f.read()
        
        return {
            "filename": filename,
            "content": content,
            "size": len(content),
            "lines": len(content.split('\n'))
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get file content: {str(e)}")


@router.put("/content/{filename}")
async def update_file_content(filename: str, content: str):
    """파일 내용 업데이트"""
    try:
        from services.plantuml_service import PlantUMLService
        
        service = FileService()
        plantuml_service = PlantUMLService()
        
        if not service.is_allowed_file(filename):
            raise HTTPException(
                status_code=400,
                detail="Only PlantUML files can be updated"
            )
        
        # PlantUML 문법 검증
        is_valid, validation_error = await plantuml_service.validate(content)
        
        file_path = await service.get_file_path(filename)
        
        # 파일 내용 업데이트
        async with aiofiles.open(file_path, 'w', encoding='utf-8') as f:
            await f.write(content)
        
        return {
            "message": "File content updated successfully",
            "filename": filename,
            "size": len(content),
            "validation": {
                "is_valid": is_valid,
                "error": validation_error if not is_valid else None
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update file content: {str(e)}")


@router.post("/validate/{filename}")
async def validate_file(filename: str):
    """파일 PlantUML 문법 검증"""
    try:
        from services.plantuml_service import PlantUMLService
        
        service = FileService()
        plantuml_service = PlantUMLService()
        
        file_path = await service.get_file_path(filename)
        
        if not file_path.exists():
            raise HTTPException(status_code=404, detail="File not found")
        
        # 파일 내용 읽기
        async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
            content = await f.read()
        
        # PlantUML 문법 검증
        is_valid, validation_error = await plantuml_service.validate(content)
        
        return {
            "filename": filename,
            "validation": {
                "is_valid": is_valid,
                "error": validation_error if not is_valid else None,
                "content_length": len(content)
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Validation failed: {str(e)}")


@router.post("/batch-upload")
async def batch_upload_files(files: List[UploadFile] = File(...)):
    """여러 파일 일괄 업로드"""
    try:
        service = FileService()
        results = []
        
        for file in files:
            try:
                # 파일 검증
                if not service.is_allowed_file(file.filename):
                    results.append({
                        "filename": file.filename,
                        "success": False,
                        "error": f"File type not allowed. Allowed extensions: {settings.ALLOWED_EXTENSIONS}"
                    })
                    continue
                
                if file.size and file.size > settings.MAX_FILE_SIZE:
                    results.append({
                        "filename": file.filename,
                        "success": False,
                        "error": f"File too large. Maximum size: {settings.MAX_FILE_SIZE} bytes"
                    })
                    continue
                
                # 파일 저장
                file_path = await service.save_uploaded_file(file)
                
                results.append({
                    "filename": file.filename,
                    "success": True,
                    "path": str(file_path),
                    "size": file.size
                })
                
            except Exception as file_error:
                results.append({
                    "filename": file.filename,
                    "success": False,
                    "error": str(file_error)
                })
        
        success_count = sum(1 for r in results if r["success"])
        
        return {
            "message": f"Batch upload completed: {success_count}/{len(files)} files successful",
            "total_files": len(files),
            "successful_uploads": success_count,
            "failed_uploads": len(files) - success_count,
            "results": results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch upload failed: {str(e)}")


@router.get("/statistics")
async def get_file_statistics():
    """파일 통계 정보"""
    try:
        service = FileService()
        files = await service.list_files()
        
        total_files = len(files)
        total_size = sum(f.get('size', 0) for f in files)
        
        # 확장자별 통계
        extensions = {}
        for file_info in files:
            if file_info.get('is_file', False):
                ext = Path(file_info['name']).suffix.lower()
                extensions[ext] = extensions.get(ext, 0) + 1
        
        return {
            "total_files": total_files,
            "total_size_bytes": total_size,
            "total_size_mb": round(total_size / (1024 * 1024), 2),
            "extensions": extensions,
            "allowed_extensions": settings.ALLOWED_EXTENSIONS,
            "max_file_size_mb": round(settings.MAX_FILE_SIZE / (1024 * 1024), 2)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get statistics: {str(e)}")


@router.post("/create-examples")
async def create_example_files():
    """예제 PlantUML 파일들 생성"""
    try:
        service = FileService()
        await service.create_example_files()
        
        # 생성된 예제 파일 목록 확인
        files = await service.list_files()
        example_files = [f for f in files if f.get('name', '').endswith('.puml')]
        
        return {
            "message": "Example files created successfully",
            "example_files": example_files,
            "total_examples": len(example_files)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create example files: {str(e)}")


@router.get("/plantuml-summary")
async def get_plantuml_summary():
    """PlantUML 파일들의 요약 정보"""
    try:
        service = FileService()
        summary = await service.get_plantuml_files_summary()
        
        return {
            "summary": summary,
            "status": "success"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get PlantUML summary: {str(e)}")


@router.post("/backup/{filename}")
async def backup_file(filename: str):
    """파일 백업 생성"""
    try:
        service = FileService()
        backup_filename = await service.backup_file(filename)
        
        return {
            "message": "File backed up successfully",
            "original_file": filename,
            "backup_file": backup_filename
        }
        
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="File not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Backup failed: {str(e)}")


@router.post("/restore/{backup_filename}")
async def restore_backup(backup_filename: str, target_filename: str):
    """백업 파일 복원"""
    try:
        service = FileService()
        await service.restore_backup(backup_filename, target_filename)
        
        return {
            "message": "File restored successfully",
            "backup_file": backup_filename,
            "restored_to": target_filename
        }
        
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Backup file not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Restore failed: {str(e)}")


@router.post("/render-file/{filename}")
async def render_file(filename: str, format: str = "svg"):
    """파일 내용을 PlantUML 다이어그램으로 렌더링"""
    try:
        from services.plantuml_service import PlantUMLService
        
        service = FileService()
        plantuml_service = PlantUMLService()
        
        file_path = await service.get_file_path(filename)
        
        if not file_path.exists():
            raise HTTPException(status_code=404, detail="File not found")
        
        # 파일 내용 읽기
        async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
            content = await f.read()
        
        # PlantUML 렌더링
        result = await plantuml_service.render(content, format)
        
        return {
            "filename": filename,
            "format": format,
            "render_success": True,
            "data": result,
            "size": len(result)
        }
        
    except Exception as e:
        return {
            "filename": filename,
            "format": format,
            "render_success": False,
            "error": str(e)
        }
