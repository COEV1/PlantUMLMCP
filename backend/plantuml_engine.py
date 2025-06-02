"""
PlantUML 엔진 연동 모듈
PlantUML 코드를 이미지로 렌더링하는 기능 제공
"""

import subprocess
import tempfile
import os
import base64
from pathlib import Path
from typing import Optional, Tuple
import plantuml
from PIL import Image
import io


class PlantUMLEngine:
    """PlantUML 렌더링 엔진"""
    
    def __init__(self):
        """PlantUML 엔진 초기화"""
        self.plantuml_server = plantuml.PlantUML(
            url='http://www.plantuml.com/plantuml/img/',
            basic_auth={},
            form_auth={},
            http_opts={},
            request_opts={}
        )
    
    def render_to_svg(self, puml_code: str) -> str:
        """PlantUML 코드를 SVG로 렌더링"""
        try:
            # PlantUML 서버를 통해 SVG 생성
            svg_data = self.plantuml_server.processes(puml_code)
            return svg_data
        except Exception as e:
            raise Exception(f"SVG 렌더링 실패: {str(e)}")
    
    def render_to_png(self, puml_code: str) -> bytes:
        """PlantUML 코드를 PNG로 렌더링"""
        try:
            # PlantUML 서버를 통해 PNG 생성
            png_data = self.plantuml_server.processes(puml_code)
            return png_data
        except Exception as e:
            raise Exception(f"PNG 렌더링 실패: {str(e)}")
    
    def validate_syntax(self, puml_code: str) -> Tuple[bool, Optional[str]]:
        """PlantUML 문법 검증"""
        try:
            # 간단한 렌더링 시도로 문법 검증
            self.render_to_svg(puml_code)
            return True, None
        except Exception as e:
            return False, str(e)
    
    def get_diagram_type(self, puml_code: str) -> str:
        """다이어그램 타입 감지"""
        puml_lower = puml_code.lower()
        
        if '@startuml' in puml_lower:
            if 'class ' in puml_lower:
                return 'class'
            elif '->' in puml_lower or 'participant' in puml_lower:
                return 'sequence'
            elif 'state ' in puml_lower:
                return 'state'
            elif 'component' in puml_lower:
                return 'component'
            elif 'usecase' in puml_lower or 'actor' in puml_lower:
                return 'usecase'
            else:
                return 'general'
        
        return 'unknown'


# 전역 엔진 인스턴스
plantuml_engine = PlantUMLEngine()
