"""
PlantUML 템플릿 저장소 관리
JSON 파일 기반 템플릿 데이터 저장 및 관리
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime
import shutil
import logging
from models.template import (
    TemplateModel,
    DiagramType,
    TemplateCategory,
    TemplateComplexity,
    TemplateSearchRequest,
    generate_template_id
)

logger = logging.getLogger(__name__)

class TemplateStorage:
    """템플릿 JSON 파일 저장소"""
    
    def __init__(self, storage_dir: str = None):
        self.storage_dir = Path(storage_dir) if storage_dir else Path(__file__).parent.parent / "data" / "templates"
        self.templates_file = self.storage_dir / "templates.json"
        self.images_dir = self.storage_dir / "images"
        
        # 디렉토리 생성
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        self.images_dir.mkdir(parents=True, exist_ok=True)
        
        # 템플릿 파일 초기화
        if not self.templates_file.exists():
            self._initialize_templates_file()
    
    def _initialize_templates_file(self):
        """템플릿 파일 초기화"""
        initial_data = {
            "templates": [],
            "metadata": {
                "version": "1.0.0",
                "created_at": datetime.now().isoformat(),
                "last_updated": datetime.now().isoformat(),
                "total_templates": 0
            }
        }
        self._save_data(initial_data)
    
    def _load_data(self) -> Dict[str, Any]:
        """템플릿 데이터 로드"""
        try:
            with open(self.templates_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            logger.error(f"템플릿 데이터 로드 실패: {e}")
            self._initialize_templates_file()
            return self._load_data()
    
    def _save_data(self, data: Dict[str, Any]):
        """템플릿 데이터 저장"""
        try:
            # 백업 생성
            if self.templates_file.exists():
                backup_file = self.templates_file.with_suffix('.json.backup')
                shutil.copy2(self.templates_file, backup_file)
            
            # 메타데이터 업데이트
            data["metadata"]["last_updated"] = datetime.now().isoformat()
            data["metadata"]["total_templates"] = len(data.get("templates", []))
            
            # datetime 객체를 JSON 직렬화 가능한 형태로 변환
            def datetime_converter(obj):
                if isinstance(obj, datetime):
                    return obj.isoformat()
                raise TypeError(f"Object of type {type(obj)} is not JSON serializable")
            
            with open(self.templates_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2, default=datetime_converter)
        except Exception as e:
            logger.error(f"템플릿 데이터 저장 실패: {e}")
            raise
    
    def create_template(self, template: TemplateModel) -> TemplateModel:
        """새 템플릿 생성"""
        data = self._load_data()
        
        # ID 중복 확인
        existing_ids = [t.get("id") for t in data["templates"]]
        if template.id in existing_ids:
            raise ValueError(f"템플릿 ID가 이미 존재합니다: {template.id}")
        
        # 템플릿을 JSON 직렬화 가능한 dict로 변환
        template_dict = template.dict()
        
        # datetime 객체를 ISO 형식 문자열로 변환
        if 'created_at' in template_dict and isinstance(template_dict['created_at'], datetime):
            template_dict['created_at'] = template_dict['created_at'].isoformat()
        if 'updated_at' in template_dict and isinstance(template_dict['updated_at'], datetime):
            template_dict['updated_at'] = template_dict['updated_at'].isoformat()
        
        # 템플릿 추가
        data["templates"].append(template_dict)
        
        self._save_data(data)
        logger.info(f"새 템플릿 생성됨: {template.id}")
        return template
    
    def get_template(self, template_id: str) -> Optional[TemplateModel]:
        """ID로 템플릿 조회"""
        data = self._load_data()
        
        for template_data in data["templates"]:
            if template_data.get("id") == template_id:
                return TemplateModel(**template_data)
        
        return None
    
    def update_template(self, template_id: str, update_data: Dict[str, Any]) -> Optional[TemplateModel]:
        """템플릿 업데이트"""
        data = self._load_data()
        
        for i, template_data in enumerate(data["templates"]):
            if template_data.get("id") == template_id:
                # 업데이트 데이터 적용
                template_data.update(update_data)
                template_data["updated_at"] = datetime.now().isoformat()
                
                data["templates"][i] = template_data
                self._save_data(data)
                
                logger.info(f"템플릿 업데이트됨: {template_id}")
                return TemplateModel(**template_data)
        
        return None
    
    def delete_template(self, template_id: str) -> bool:
        """템플릿 삭제"""
        data = self._load_data()
        
        for i, template_data in enumerate(data["templates"]):
            if template_data.get("id") == template_id:
                data["templates"].pop(i)
                self._save_data(data)
                logger.info(f"템플릿 삭제됨: {template_id}")
                return True
        
        return False
    
    def search_templates(self, search_request: TemplateSearchRequest) -> Tuple[List[TemplateModel], int]:
        """템플릿 검색"""
        data = self._load_data()
        templates = [TemplateModel(**t) for t in data["templates"]]
        
        # 필터링
        if search_request.query:
            query = search_request.query.lower()
            templates = [t for t in templates if 
                        query in t.title.lower() or 
                        query in t.description.lower() or
                        any(query in tag for tag in t.tags)]
        
        if search_request.diagram_type:
            templates = [t for t in templates if t.diagram_type == search_request.diagram_type]
        
        if search_request.category:
            templates = [t for t in templates if t.category == search_request.category]
        
        if search_request.complexity:
            templates = [t for t in templates if t.complexity == search_request.complexity]
        
        if search_request.tags:
            templates = [t for t in templates if 
                        any(tag in t.tags for tag in search_request.tags)]
        
        if search_request.author:
            templates = [t for t in templates if t.author == search_request.author]
        
        if search_request.is_featured is not None:
            templates = [t for t in templates if t.is_featured == search_request.is_featured]
        
        # 정렬
        reverse = search_request.sort_order == "desc"
        if search_request.sort_by == "usage_count":
            templates.sort(key=lambda x: x.usage_count, reverse=reverse)
        elif search_request.sort_by == "rating":
            templates.sort(key=lambda x: x.rating, reverse=reverse)
        elif search_request.sort_by == "created_at":
            templates.sort(key=lambda x: x.created_at, reverse=reverse)
        elif search_request.sort_by == "title":
            templates.sort(key=lambda x: x.title.lower(), reverse=reverse)
        
        total = len(templates)
        
        # 페이지네이션
        start = search_request.offset
        end = start + search_request.limit
        templates = templates[start:end]
        
        return templates, total
    
    def get_template_statistics(self) -> Dict[str, Any]:
        """템플릿 통계 정보"""
        data = self._load_data()
        templates = data["templates"]
        
        stats = {
            "total_templates": len(templates),
            "by_diagram_type": {},
            "by_category": {},
            "by_complexity": {},
            "featured_count": 0,
            "average_rating": 0,
            "total_usage": 0
        }
        
        total_rating = 0
        rated_count = 0
        
        for template in templates:
            # 다이어그램 타입별
            dtype = template.get("diagram_type", "unknown")
            stats["by_diagram_type"][dtype] = stats["by_diagram_type"].get(dtype, 0) + 1
            
            # 카테고리별
            category = template.get("category", "unknown")
            stats["by_category"][category] = stats["by_category"].get(category, 0) + 1
            
            # 복잡도별
            complexity = template.get("complexity", "unknown")
            stats["by_complexity"][complexity] = stats["by_complexity"].get(complexity, 0) + 1
            
            # 추천 템플릿
            if template.get("is_featured", False):
                stats["featured_count"] += 1
            
            # 평점 계산
            rating = template.get("rating", 0)
            rating_count = template.get("rating_count", 0)
            if rating > 0 and rating_count > 0:
                total_rating += rating * rating_count
                rated_count += rating_count
            
            # 사용량
            stats["total_usage"] += template.get("usage_count", 0)
        
        if rated_count > 0:
            stats["average_rating"] = round(total_rating / rated_count, 2)
        
        return stats

# 전역 인스턴스
template_storage = TemplateStorage()
