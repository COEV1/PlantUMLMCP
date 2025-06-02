"""
파일 관리 서비스
"""

import os
import aiofiles
from pathlib import Path
from typing import List, Optional
from fastapi import UploadFile
from datetime import datetime
from config import settings


class FileService:
    """파일 업로드, 다운로드, 관리 서비스"""
    
    def __init__(self):
        self.upload_dir = Path(__file__).parent.parent / "uploads"
        self.temp_dir = Path(__file__).parent.parent / "temp"
        
        # 디렉토리 생성
        self.upload_dir.mkdir(exist_ok=True)
        self.temp_dir.mkdir(exist_ok=True)
    
    def is_allowed_file(self, filename: str) -> bool:
        """허용된 파일 확장자인지 확인"""
        if not filename:
            return False
        
        file_ext = Path(filename).suffix.lower()
        return file_ext in settings.ALLOWED_EXTENSIONS
    
    async def save_uploaded_file(self, file: UploadFile) -> Path:
        """업로드된 파일 저장"""
        file_path = self.upload_dir / file.filename
        
        async with aiofiles.open(file_path, 'wb') as f:
            content = await file.read()
            await f.write(content)
        
        return file_path
    
    async def get_file_path(self, filename: str) -> Path:
        """파일 경로 조회"""
        return self.upload_dir / filename
    
    async def list_files(self, path: Optional[str] = None) -> List[dict]:
        """파일 목록 조회"""
        target_dir = self.upload_dir
        if path:
            target_dir = target_dir / path
        
        files = []
        try:
            for item in target_dir.iterdir():
                stat = item.stat()
                files.append({
                    "name": item.name,
                    "size": stat.st_size,
                    "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                    "path": str(item.relative_to(self.upload_dir)),
                    "is_file": item.is_file()
                })
        except Exception:
            pass  # 디렉토리가 존재하지 않는 경우
        
        return files
    
    async def delete_file(self, filename: str) -> bool:
        """파일 삭제"""
        file_path = self.upload_dir / filename
        try:
            if file_path.exists():
                file_path.unlink()
                return True
        except Exception:
            pass
        return False
    
    async def stream_file(self, file_path: Path):
        """파일 스트리밍"""
        async with aiofiles.open(file_path, 'rb') as f:
            while chunk := await f.read(8192):
                yield chunk
