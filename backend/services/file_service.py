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
    
    def get_file_metadata(self, file_path: Path) -> dict:
        """파일 메타데이터 추출"""
        try:
            stat = file_path.stat()
            return {
                "name": file_path.name,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "created": datetime.fromtimestamp(stat.st_ctime).isoformat(),
                "path": str(file_path.relative_to(self.upload_dir)),
                "is_file": file_path.is_file(),
                "extension": file_path.suffix.lower(),
                "is_plantuml": self.is_plantuml_file(file_path.name)
            }
        except Exception:
            return {}
    
    def is_plantuml_file(self, filename: str) -> bool:
        """PlantUML 파일인지 확인"""
        if not filename:
            return False
        ext = Path(filename).suffix.lower()
        return ext in ['.puml', '.plantuml', '.pu']
    
    async def create_example_files(self):
        """예제 PlantUML 파일들 생성"""
        examples = {
            "sequence_diagram.puml": """@startuml
title Simple Sequence Diagram

Alice -> Bob: Hello Bob, how are you?
Bob --> Alice: I am good thanks!
Alice -> Bob: What are you doing?
Bob --> Alice: I am working on PlantUML
@enduml""",
            
            "class_diagram.puml": """@startuml
title Simple Class Diagram

class User {
  -String name
  -String email
  +getName()
  +setName()
  +getEmail()
  +setEmail()
}

class Order {
  -int id
  -Date orderDate
  -List<Item> items
  +addItem()
  +removeItem()
  +getTotal()
}

User ||--o{ Order : places
@enduml""",
            
            "activity_diagram.puml": """@startuml
title Simple Activity Diagram

start
:Initialize System;
if (User Authenticated?) then (yes)
  :Load User Profile;
  :Display Dashboard;
else (no)
  :Show Login Page;
  :User Login;
  if (Credentials Valid?) then (yes)
    :Load User Profile;
    :Display Dashboard;
  else (no)
    :Show Error Message;
    stop
  endif
endif
:User Interaction;
stop
@enduml""",
            
            "use_case_diagram.puml": """@startuml
title PlantUMLMCP Use Case Diagram

left to right direction
skinparam packageStyle rectangle

actor User
actor Admin

rectangle PlantUMLMCP {
  User --> (Create Diagram)
  User --> (Edit Diagram) 
  User --> (Save Diagram)
  User --> (Export Diagram)
  User --> (View Diagram)
  
  Admin --> (Manage Files)
  Admin --> (Configure System)
  Admin --> (Monitor Usage)
  
  (Create Diagram) .> (Validate Syntax) : include
  (Edit Diagram) .> (Validate Syntax) : include
  (Export Diagram) .> (Render Diagram) : include
}
@enduml"""
        }
        
        for filename, content in examples.items():
            file_path = self.upload_dir / filename
            if not file_path.exists():
                async with aiofiles.open(file_path, 'w', encoding='utf-8') as f:
                    await f.write(content)
    
    async def get_plantuml_files_summary(self) -> dict:
        """PlantUML 파일들의 요약 정보"""
        files = await self.list_files()
        plantuml_files = [f for f in files if self.is_plantuml_file(f.get('name', ''))]
        
        total_plantuml_files = len(plantuml_files)
        total_plantuml_size = sum(f.get('size', 0) for f in plantuml_files)
        
        # 다이어그램 타입별 분류 (간단한 휴리스틱)
        diagram_types = {
            'sequence': 0,
            'class': 0,
            'activity': 0,
            'usecase': 0,
            'component': 0,
            'state': 0,
            'other': 0
        }
        
        for file_info in plantuml_files:
            try:
                file_path = self.upload_dir / file_info['name']
                async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
                    content = await f.read()
                
                content_lower = content.lower()
                if 'participant' in content_lower or '->' in content_lower:
                    diagram_types['sequence'] += 1
                elif 'class ' in content_lower:
                    diagram_types['class'] += 1
                elif 'start' in content_lower and 'stop' in content_lower:
                    diagram_types['activity'] += 1
                elif 'actor' in content_lower or 'usecase' in content_lower:
                    diagram_types['usecase'] += 1
                elif 'component' in content_lower:
                    diagram_types['component'] += 1
                elif 'state' in content_lower:
                    diagram_types['state'] += 1
                else:
                    diagram_types['other'] += 1
                    
            except Exception:
                diagram_types['other'] += 1
        
        return {
            "total_plantuml_files": total_plantuml_files,
            "total_plantuml_size_bytes": total_plantuml_size,
            "total_plantuml_size_kb": round(total_plantuml_size / 1024, 2),
            "diagram_types": diagram_types,
            "recent_files": sorted(plantuml_files, key=lambda x: x.get('modified', ''), reverse=True)[:5]
        }
    
    async def backup_file(self, filename: str) -> str:
        """파일 백업 생성"""
        source_path = self.upload_dir / filename
        
        if not source_path.exists():
            raise FileNotFoundError(f"File {filename} not found")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"{source_path.stem}_backup_{timestamp}{source_path.suffix}"
        backup_path = self.upload_dir / backup_filename
        
        # 파일 복사
        async with aiofiles.open(source_path, 'rb') as src:
            content = await src.read()
            async with aiofiles.open(backup_path, 'wb') as dst:
                await dst.write(content)
        
        return backup_filename
    
    async def restore_backup(self, backup_filename: str, target_filename: str):
        """백업 파일 복원"""
        backup_path = self.upload_dir / backup_filename
        target_path = self.upload_dir / target_filename
        
        if not backup_path.exists():
            raise FileNotFoundError(f"Backup file {backup_filename} not found")
        
        # 현재 파일 백업 (안전장치)
        if target_path.exists():
            await self.backup_file(target_filename)
        
        # 백업 파일을 타겟으로 복사
        async with aiofiles.open(backup_path, 'rb') as src:
            content = await src.read()
            async with aiofiles.open(target_path, 'wb') as dst:
                await dst.write(content)
