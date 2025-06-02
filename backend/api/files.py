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
