"""
PlantUML 템플릿 데이터 모델
다양한 다이어그램 타입별 템플릿 관리를 위한 데이터 구조 정의
"""

from enum import Enum
from datetime import datetime
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field, validator
import json
import os
from pathlib import Path

class DiagramType(str, Enum):
    """PlantUML 다이어그램 타입 정의"""
    SEQUENCE = "sequence"           # 시퀀스 다이어그램
    CLASS = "class"                 # 클래스 다이어그램
    USECASE = "usecase"             # 유스케이스 다이어그램
    ACTIVITY = "activity"           # 액티비티 다이어그램
    COMPONENT = "component"         # 컴포넌트 다이어그램
    STATE = "state"                 # 상태 다이어그램
    OBJECT = "object"               # 객체 다이어그램
    DEPLOYMENT = "deployment"       # 배포 다이어그램
    TIMING = "timing"               # 타이밍 다이어그램
    NETWORK = "network"             # 네트워크 다이어그램
    MINDMAP = "mindmap"             # 마인드맵
    WBS = "wbs"                     # 작업 분해 구조
    JSON = "json"                   # JSON 다이어그램
    YAML = "yaml"                   # YAML 다이어그램
    ENTITY_RELATIONSHIP = "er"      # ER 다이어그램

class TemplateCategory(str, Enum):
    """템플릿 카테고리 정의"""
    BUSINESS = "business"           # 비즈니스 프로세스
    SOFTWARE = "software"           # 소프트웨어 아키텍처
    SYSTEM = "system"               # 시스템 설계
    DATABASE = "database"           # 데이터베이스 설계
    NETWORK = "network"             # 네트워크 아키텍처
    PROJECT = "project"             # 프로젝트 관리
    EDUCATION = "education"         # 교육/학습
    GENERAL = "general"             # 일반적인 용도

class TemplateComplexity(str, Enum):
    """템플릿 복잡도 레벨"""
    BEGINNER = "beginner"           # 초급 (기본 구조)
    INTERMEDIATE = "intermediate"   # 중급 (상세 구조)
    ADVANCED = "advanced"           # 고급 (복잡한 구조)
    EXPERT = "expert"               # 전문가 (매우 복잡한 구조)

class TemplateModel(BaseModel):
    """템플릿 메인 데이터 모델"""
    
    # 기본 정보
    id: str = Field(..., description="템플릿 고유 ID")
    title: str = Field(..., min_length=1, max_length=100, description="템플릿 제목")
    description: str = Field(..., min_length=1, max_length=500, description="템플릿 설명")
    
    # 다이어그램 정보
    diagram_type: DiagramType = Field(..., description="다이어그램 타입")
    category: TemplateCategory = Field(..., description="템플릿 카테고리")
    complexity: TemplateComplexity = Field(..., description="복잡도 레벨")
    
    # 템플릿 콘텐츠
    plantuml_code: str = Field(..., min_length=10, description="PlantUML 소스 코드")
    preview_image: Optional[str] = Field(None, description="미리보기 이미지 경로")
    
    # 메타데이터
    tags: List[str] = Field(default_factory=list, description="검색용 태그")
    author: str = Field(default="system", description="작성자")
    version: str = Field(default="1.0.0", description="템플릿 버전")
    
    # 사용 통계
    usage_count: int = Field(default=0, description="사용 횟수")
    rating: float = Field(default=0.0, ge=0.0, le=5.0, description="평점 (0-5)")
    rating_count: int = Field(default=0, description="평점 참여자 수")
    
    # 시간 정보
    created_at: datetime = Field(default_factory=datetime.now, description="생성 시간")
    updated_at: datetime = Field(default_factory=datetime.now, description="수정 시간")
    
    # 추가 속성
    variables: Dict[str, Any] = Field(default_factory=dict, description="템플릿 변수")
    instructions: Optional[str] = Field(None, description="사용 지침")
    related_templates: List[str] = Field(default_factory=list, description="관련 템플릿 ID")
    
    # 상태 정보
    is_public: bool = Field(default=True, description="공개 여부")
    is_featured: bool = Field(default=False, description="추천 템플릿 여부")
    is_active: bool = Field(default=True, description="활성화 여부")

    @validator('tags')
    def validate_tags(cls, v):
        """태그 검증 - 소문자, 언더스코어, 하이픈만 허용"""
        validated_tags = []
        for tag in v:
            if not isinstance(tag, str):
                continue
            tag = tag.lower().strip()
            if tag and all(c.isalnum() or c in '_-' for c in tag):
                validated_tags.append(tag)
        return validated_tags[:10]  # 최대 10개 태그

    @validator('plantuml_code')
    def validate_plantuml_code(cls, v):
        """PlantUML 코드 기본 검증"""
        if not v.strip().startswith('@startuml'):
            v = f"@startuml\n{v.strip()}\n@enduml"
        elif not v.strip().endswith('@enduml'):
            v = f"{v.strip()}\n@enduml"
        return v

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

class TemplateSearchRequest(BaseModel):
    """템플릿 검색 요청 모델"""
    query: Optional[str] = Field(None, description="검색어")
    diagram_type: Optional[DiagramType] = Field(None, description="다이어그램 타입 필터")
    category: Optional[TemplateCategory] = Field(None, description="카테고리 필터")
    complexity: Optional[TemplateComplexity] = Field(None, description="복잡도 필터")
    tags: List[str] = Field(default_factory=list, description="태그 필터")
    author: Optional[str] = Field(None, description="작성자 필터")
    is_featured: Optional[bool] = Field(None, description="추천 템플릿 필터")
    sort_by: str = Field(default="usage_count", description="정렬 기준")
    sort_order: str = Field(default="desc", description="정렬 순서")
    limit: int = Field(default=20, ge=1, le=100, description="결과 개수")
    offset: int = Field(default=0, ge=0, description="결과 시작 위치")

class TemplateCreateRequest(BaseModel):
    """템플릿 생성 요청 모델"""
    title: str = Field(..., min_length=1, max_length=100)
    description: str = Field(..., min_length=1, max_length=500)
    diagram_type: DiagramType
    category: TemplateCategory
    complexity: TemplateComplexity = Field(default=TemplateComplexity.BEGINNER)
    plantuml_code: str = Field(..., min_length=10)
    tags: List[str] = Field(default_factory=list)
    variables: Dict[str, Any] = Field(default_factory=dict)
    instructions: Optional[str] = None
    is_public: bool = Field(default=True)

class TemplateUpdateRequest(BaseModel):
    """템플릿 수정 요청 모델"""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, min_length=1, max_length=500)
    category: Optional[TemplateCategory] = None
    complexity: Optional[TemplateComplexity] = None
    plantuml_code: Optional[str] = Field(None, min_length=10)
    tags: Optional[List[str]] = None
    variables: Optional[Dict[str, Any]] = None
    instructions: Optional[str] = None
    is_public: Optional[bool] = None
    is_featured: Optional[bool] = None

class TemplateResponse(BaseModel):
    """템플릿 응답 모델"""
    template: TemplateModel
    success: bool = True
    message: Optional[str] = None

class TemplateListResponse(BaseModel):
    """템플릿 목록 응답 모델"""
    templates: List[TemplateModel]
    total: int
    offset: int
    limit: int
    success: bool = True
    message: Optional[str] = None

# 유틸리티 함수들

def get_default_template_variables(diagram_type: DiagramType) -> Dict[str, Any]:
    """다이어그램 타입별 기본 변수 반환"""
    defaults = {
        DiagramType.SEQUENCE: {
            "actors": ["User", "System", "Database"],
            "max_actors": 5,
            "show_footbox": True
        },
        DiagramType.CLASS: {
            "show_attributes": True,
            "show_methods": True,
            "show_packages": True,
            "max_classes": 10
        },
        DiagramType.USECASE: {
            "actors": ["User", "Admin"],
            "system_name": "System",
            "max_usecases": 8
        },
        DiagramType.ACTIVITY: {
            "start_with_start": True,
            "end_with_stop": True,
            "show_conditions": True
        },
        DiagramType.COMPONENT: {
            "show_interfaces": True,
            "show_dependencies": True,
            "max_components": 10
        }
    }
    return defaults.get(diagram_type, {})

def get_template_suggestions(diagram_type: DiagramType) -> List[str]:
    """다이어그램 타입별 추천 태그 반환"""
    suggestions = {
        DiagramType.SEQUENCE: ["api", "workflow", "interaction", "process", "communication"],
        DiagramType.CLASS: ["object_oriented", "inheritance", "association", "model", "architecture"],
        DiagramType.USECASE: ["requirements", "user_story", "functional", "actors", "system"],
        DiagramType.ACTIVITY: ["process", "workflow", "decision", "parallel", "condition"],
        DiagramType.COMPONENT: ["architecture", "module", "interface", "dependency", "system"]
    }
    return suggestions.get(diagram_type, ["general", "basic", "template"])

def generate_template_id(title: str, diagram_type: DiagramType) -> str:
    """템플릿 ID 생성"""
    import re
    import uuid
    
    # 제목을 snake_case로 변환
    clean_title = re.sub(r'[^\w\s-]', '', title.lower())
    clean_title = re.sub(r'[-\s]+', '_', clean_title)
    
    # 다이어그램 타입과 조합
    short_id = str(uuid.uuid4())[:8]
    return f"{diagram_type.value}_{clean_title}_{short_id}"
