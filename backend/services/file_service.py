"""
파일 관리 서비스 - 로컬 파일 시스템 연동
"""

import os
import aiofiles
import shutil
from pathlib import Path
from typing import List, Optional, Dict, Any
from fastapi import UploadFile, HTTPException
from datetime import datetime
import hashlib
import json
from config import settings


class FileService:
    """파일 업로드, 다운로드, 관리 서비스 - 로컬 파일 시스템 연동"""
    
    def __init__(self):
        self.upload_dir = Path(__file__).parent.parent / "uploads"
        self.temp_dir = Path(__file__).parent.parent / "temp"
        self.workspace_dir = Path.home() / "PlantUMLMCP_Workspace"
        
        # 디렉토리 생성
        self.upload_dir.mkdir(exist_ok=True)
        self.temp_dir.mkdir(exist_ok=True)
        self.workspace_dir.mkdir(exist_ok=True)
        
        # 프로젝트 메타데이터 파일
        self.projects_file = self.workspace_dir / "projects.json"
        self.settings_file = self.workspace_dir / "settings.json"
    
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

    # === 로컬 파일 시스템 연동 기능 ===
    
    async def initialize_workspace(self) -> Dict[str, Any]:
        """워크스페이스 초기화"""
        try:
            # 기본 프로젝트 구조 생성
            default_project = self.workspace_dir / "default"
            default_project.mkdir(exist_ok=True)
            
            # 프로젝트 메타데이터 초기화
            if not self.projects_file.exists():
                projects_data = {
                    "projects": [
                        {
                            "id": "default",
                            "name": "Default Project",
                            "path": str(default_project),
                            "created": datetime.now().isoformat(),
                            "last_accessed": datetime.now().isoformat(),
                            "description": "기본 PlantUML 프로젝트"
                        }
                    ],
                    "current_project": "default"
                }
                async with aiofiles.open(self.projects_file, 'w', encoding='utf-8') as f:
                    await f.write(json.dumps(projects_data, indent=2, ensure_ascii=False))
            
            # 설정 파일 초기화
            if not self.settings_file.exists():
                settings_data = {
                    "theme": "light",
                    "auto_save": True,
                    "auto_save_interval": 30,
                    "backup_enabled": True,
                    "backup_count": 5,
                    "default_diagram_type": "sequence",
                    "workspace_path": str(self.workspace_dir)
                }
                async with aiofiles.open(self.settings_file, 'w', encoding='utf-8') as f:
                    await f.write(json.dumps(settings_data, indent=2, ensure_ascii=False))
            
            return {
                "status": "success",
                "workspace_path": str(self.workspace_dir),
                "message": "워크스페이스 초기화 완료"
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"워크스페이스 초기화 실패: {str(e)}"
            }
    
    async def create_project(self, project_name: str, description: str = "") -> Dict[str, Any]:
        """새 프로젝트 생성"""
        try:
            # 프로젝트 ID 생성 (이름을 기반으로 한 안전한 ID)
            project_id = "".join(c.lower() if c.isalnum() else "_" for c in project_name)
            project_path = self.workspace_dir / project_id
            
            if project_path.exists():
                return {
                    "status": "error",
                    "message": f"프로젝트 '{project_name}'이 이미 존재합니다."
                }
            
            # 프로젝트 디렉토리 생성
            project_path.mkdir(parents=True, exist_ok=True)
            
            # 기본 폴더 구조 생성
            (project_path / "diagrams").mkdir(exist_ok=True)
            (project_path / "templates").mkdir(exist_ok=True)
            (project_path / "exports").mkdir(exist_ok=True)
            
            # 프로젝트 메타데이터 업데이트
            projects_data = await self.load_projects()
            new_project = {
                "id": project_id,
                "name": project_name,
                "path": str(project_path),
                "created": datetime.now().isoformat(),
                "last_accessed": datetime.now().isoformat(),
                "description": description,
                "file_count": 0,
                "total_size": 0
            }
            
            projects_data["projects"].append(new_project)
            await self.save_projects(projects_data)
            
            # 예제 파일 생성
            await self.create_example_file_in_project(project_id, "welcome.puml")
            
            return {
                "status": "success",
                "project": new_project,
                "message": f"프로젝트 '{project_name}' 생성 완료"
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"프로젝트 생성 실패: {str(e)}"
            }
    
    async def list_projects(self) -> Dict[str, Any]:
        """프로젝트 목록 조회"""
        try:
            projects_data = await self.load_projects()
            
            # 각 프로젝트의 상세 정보 업데이트
            for project in projects_data["projects"]:
                project_path = Path(project["path"])
                if project_path.exists():
                    files = await self.list_project_files(project["id"])
                    project["file_count"] = len([f for f in files if f.get("is_file")])
                    project["total_size"] = sum(f.get("size", 0) for f in files if f.get("is_file"))
                else:
                    project["file_count"] = 0
                    project["total_size"] = 0
            
            await self.save_projects(projects_data)
            
            return {
                "status": "success",
                "projects": projects_data["projects"],
                "current_project": projects_data.get("current_project", "default")
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"프로젝트 목록 조회 실패: {str(e)}"
            }
    
    async def switch_project(self, project_id: str) -> Dict[str, Any]:
        """현재 프로젝트 변경"""
        try:
            projects_data = await self.load_projects()
            
            # 프로젝트 존재 확인
            project = next((p for p in projects_data["projects"] if p["id"] == project_id), None)
            if not project:
                return {
                    "status": "error",
                    "message": f"프로젝트 '{project_id}'를 찾을 수 없습니다."
                }
            
            # 현재 프로젝트 업데이트
            projects_data["current_project"] = project_id
            project["last_accessed"] = datetime.now().isoformat()
            
            await self.save_projects(projects_data)
            
            return {
                "status": "success",
                "current_project": project,
                "message": f"프로젝트 '{project['name']}' 로 변경 완료"
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"프로젝트 변경 실패: {str(e)}"
            }
    
    async def list_project_files(self, project_id: str, path: str = "") -> List[Dict[str, Any]]:
        """프로젝트 내 파일 목록 조회"""
        try:
            projects_data = await self.load_projects()
            project = next((p for p in projects_data["projects"] if p["id"] == project_id), None)
            
            if not project:
                return []
            
            project_path = Path(project["path"])
            target_path = project_path / path if path else project_path
            
            if not target_path.exists():
                return []
            
            files = []
            for item in target_path.iterdir():
                try:
                    stat = item.stat()
                    relative_path = item.relative_to(project_path)
                    
                    file_info = {
                        "name": item.name,
                        "path": str(relative_path),
                        "full_path": str(item),
                        "size": stat.st_size,
                        "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                        "created": datetime.fromtimestamp(stat.st_ctime).isoformat(),
                        "is_file": item.is_file(),
                        "is_directory": item.is_dir(),
                        "extension": item.suffix.lower() if item.is_file() else "",
                        "is_plantuml": self.is_plantuml_file(item.name) if item.is_file() else False
                    }
                    
                    if item.is_file() and self.is_plantuml_file(item.name):
                        # PlantUML 파일에 대한 추가 정보
                        file_info["diagram_type"] = await self.detect_diagram_type(item)
                        file_info["line_count"] = await self.count_file_lines(item)
                    
                    files.append(file_info)
                except Exception:
                    continue
            
            # 정렬: 디렉토리 우선, 그 다음 이름순
            files.sort(key=lambda x: (x["is_file"], x["name"].lower()))
            
            return files
        except Exception as e:
            return []
    
    async def read_project_file(self, project_id: str, file_path: str) -> Dict[str, Any]:
        """프로젝트 파일 읽기"""
        try:
            projects_data = await self.load_projects()
            project = next((p for p in projects_data["projects"] if p["id"] == project_id), None)
            
            if not project:
                return {
                    "status": "error",
                    "message": f"프로젝트 '{project_id}'를 찾을 수 없습니다."
                }
            
            full_path = Path(project["path"]) / file_path
            
            if not full_path.exists() or not full_path.is_file():
                return {
                    "status": "error",
                    "message": f"파일 '{file_path}'을 찾을 수 없습니다."
                }
            
            # 파일 내용 읽기
            async with aiofiles.open(full_path, 'r', encoding='utf-8') as f:
                content = await f.read()
            
            # 파일 메타데이터
            stat = full_path.stat()
            metadata = {
                "name": full_path.name,
                "path": file_path,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "created": datetime.fromtimestamp(stat.st_ctime).isoformat(),
                "extension": full_path.suffix.lower(),
                "is_plantuml": self.is_plantuml_file(full_path.name),
                "checksum": hashlib.md5(content.encode()).hexdigest(),
                "line_count": content.count('\n') + 1
            }
            
            if self.is_plantuml_file(full_path.name):
                metadata["diagram_type"] = await self.detect_diagram_type(full_path)
            
            return {
                "status": "success",
                "content": content,
                "metadata": metadata
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"파일 읽기 실패: {str(e)}"
            }
    
    async def save_project_file(self, project_id: str, file_path: str, content: str) -> Dict[str, Any]:
        """프로젝트 파일 저장"""
        try:
            projects_data = await self.load_projects()
            project = next((p for p in projects_data["projects"] if p["id"] == project_id), None)
            
            if not project:
                return {
                    "status": "error",
                    "message": f"프로젝트 '{project_id}'를 찾을 수 없습니다."
                }
            
            full_path = Path(project["path"]) / file_path
            
            # 디렉토리 생성 (필요한 경우)
            full_path.parent.mkdir(parents=True, exist_ok=True)
            
            # 기존 파일 백업 (존재하는 경우)
            if full_path.exists():
                await self.create_file_backup(project_id, file_path)
            
            # 파일 저장
            async with aiofiles.open(full_path, 'w', encoding='utf-8') as f:
                await f.write(content)
            
            # 메타데이터 반환
            stat = full_path.stat()
            metadata = {
                "name": full_path.name,
                "path": file_path,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "checksum": hashlib.md5(content.encode()).hexdigest(),
                "line_count": content.count('\n') + 1
            }
            
            return {
                "status": "success",
                "metadata": metadata,
                "message": f"파일 '{file_path}' 저장 완료"
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"파일 저장 실패: {str(e)}"
            }
    
    async def delete_project_file(self, project_id: str, file_path: str) -> Dict[str, Any]:
        """프로젝트 파일 삭제"""
        try:
            projects_data = await self.load_projects()
            project = next((p for p in projects_data["projects"] if p["id"] == project_id), None)
            
            if not project:
                return {
                    "status": "error",
                    "message": f"프로젝트 '{project_id}'를 찾을 수 없습니다."
                }
            
            full_path = Path(project["path"]) / file_path
            
            if not full_path.exists():
                return {
                    "status": "error",
                    "message": f"파일 '{file_path}'을 찾을 수 없습니다."
                }
            
            # 백업 생성
            await self.create_file_backup(project_id, file_path)
            
            # 파일 삭제
            if full_path.is_file():
                full_path.unlink()
            elif full_path.is_dir():
                shutil.rmtree(full_path)
            
            return {
                "status": "success",
                "message": f"파일 '{file_path}' 삭제 완료"
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"파일 삭제 실패: {str(e)}"
            }
    
    async def create_file_backup(self, project_id: str, file_path: str) -> str:
        """파일 백업 생성"""
        try:
            projects_data = await self.load_projects()
            project = next((p for p in projects_data["projects"] if p["id"] == project_id), None)
            
            if not project:
                raise Exception(f"프로젝트 '{project_id}' 를 찾을 수 없습니다.")
            
            source_path = Path(project["path"]) / file_path
            
            if not source_path.exists():
                raise Exception(f"파일 '{file_path}' 을 찾을 수 없습니다.")
            
            # 백업 디렉토리 생성
            backup_dir = Path(project["path"]) / ".backups"
            backup_dir.mkdir(exist_ok=True)
            
            # 백업 파일명 생성
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"{source_path.stem}_backup_{timestamp}{source_path.suffix}"
            backup_path = backup_dir / backup_filename
            
            # 백업 파일 생성
            if source_path.is_file():
                async with aiofiles.open(source_path, 'rb') as src:
                    content = await src.read()
                    async with aiofiles.open(backup_path, 'wb') as dst:
                        await dst.write(content)
            
            return backup_filename
        except Exception as e:
            raise Exception(f"백업 생성 실패: {str(e)}")
    
    # === 유틸리티 메서드들 ===
    
    async def load_projects(self) -> Dict[str, Any]:
        """프로젝트 메타데이터 로드"""
        try:
            if self.projects_file.exists():
                async with aiofiles.open(self.projects_file, 'r', encoding='utf-8') as f:
                    content = await f.read()
                    return json.loads(content)
            else:
                return {"projects": [], "current_project": None}
        except Exception:
            return {"projects": [], "current_project": None}
    
    async def save_projects(self, projects_data: Dict[str, Any]):
        """프로젝트 메타데이터 저장"""
        async with aiofiles.open(self.projects_file, 'w', encoding='utf-8') as f:
            await f.write(json.dumps(projects_data, indent=2, ensure_ascii=False))
    
    async def detect_diagram_type(self, file_path: Path) -> str:
        """PlantUML 다이어그램 타입 감지"""
        try:
            async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
                content = await f.read()
            
            content_lower = content.lower()
            
            if 'participant' in content_lower or '->' in content_lower:
                return 'sequence'
            elif 'class ' in content_lower or 'interface ' in content_lower:
                return 'class'
            elif 'start' in content_lower and ('stop' in content_lower or 'end' in content_lower):
                return 'activity'
            elif 'actor' in content_lower or 'usecase' in content_lower:
                return 'usecase'
            elif 'component' in content_lower:
                return 'component'
            elif 'state' in content_lower:
                return 'state'
            elif 'node' in content_lower or 'artifact' in content_lower:
                return 'deployment'
            elif 'package' in content_lower:
                return 'package'
            else:
                return 'unknown'
        except Exception:
            return 'unknown'
    
    async def count_file_lines(self, file_path: Path) -> int:
        """파일 줄 수 계산"""
        try:
            async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
                content = await f.read()
                return content.count('\n') + 1
        except Exception:
            return 0
    
    async def create_example_file_in_project(self, project_id: str, filename: str):
        """프로젝트에 예제 파일 생성"""
        welcome_content = f"""@startuml
title Welcome to PlantUMLMCP
note top : Project: {project_id}

participant User
participant PlantUMLMCP
participant "AI Assistant" as AI

User -> PlantUMLMCP: Open Editor
PlantUMLMCP -> User: Show Interface

User -> PlantUMLMCP: Create Diagram
PlantUMLMCP -> AI: Request Help (Optional)
AI -> PlantUMLMCP: Provide Suggestions
PlantUMLMCP -> User: Show Result

note over User, AI
  Welcome to your new PlantUML project!
  Start creating amazing diagrams.
end note
@enduml"""
        
        await self.save_project_file(project_id, filename, welcome_content)
