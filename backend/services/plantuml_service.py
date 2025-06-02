"""
PlantUML 처리 서비스
"""

import asyncio
import tempfile
import os
from pathlib import Path
from typing import Tuple, Optional
import plantuml
from config import settings


class PlantUMLService:
    """PlantUML 다이어그램 생성 및 처리 서비스"""
    
    def __init__(self):
        # SVG 형식으로 지정
        self.plantuml_server = plantuml.PlantUML(url='http://www.plantuml.com/plantuml/svg/')
        self.plantuml_png_server = plantuml.PlantUML(url='http://www.plantuml.com/plantuml/img/')
        self.plantuml_txt_server = plantuml.PlantUML(url='http://www.plantuml.com/plantuml/txt/')
        
    async def test_engine(self) -> bool:
        """PlantUML 엔진 테스트"""
        try:
            test_code = "@startuml\nAlice -> Bob\n@enduml"
            result = await self.render(test_code, "svg")
            return result is not None and len(result) > 0
        except Exception:
            return False
    
    async def render(self, code: str, format: str = "svg") -> str:
        """PlantUML 코드를 지정된 형식으로 렌더링"""
        try:
            # 비동기 처리를 위해 별도 스레드에서 실행
            loop = asyncio.get_event_loop()
            
            if format == "svg":
                result = await loop.run_in_executor(
                    None, 
                    self._render_svg, 
                    code
                )
            elif format == "png":
                result = await loop.run_in_executor(
                    None, 
                    self._render_png, 
                    code
                )
            elif format == "txt":
                result = await loop.run_in_executor(
                    None, 
                    self._render_txt, 
                    code
                )
            else:
                raise ValueError(f"Unsupported format: {format}")
            
            return result
            
        except Exception as e:
            raise Exception(f"Rendering failed: {str(e)}")
    
    def _render_svg(self, code: str) -> str:
        """SVG 형식으로 렌더링"""
        # PlantUML 라이브러리를 사용한 SVG 생성
        result = self.plantuml_server.processes(code)
        # bytes를 string으로 변환
        if isinstance(result, bytes):
            return result.decode('utf-8')
        return result
    
    def _render_png(self, code: str) -> str:
        """PNG 형식으로 렌더링 (Base64 인코딩)"""
        import base64
        png_data = self.plantuml_png_server.processes(code)
        return base64.b64encode(png_data).decode('utf-8') if png_data else ""
    
    def _render_txt(self, code: str) -> str:
        """텍스트 형식으로 렌더링"""
        # PlantUML의 텍스트 출력 사용
        try:
            result = self.plantuml_txt_server.processes(code)
            if isinstance(result, bytes):
                return result.decode('utf-8')
            return result
        except Exception:
            return f"PlantUML Code:\n{code}\n\n[ASCII diagram generation failed]"
    
    async def validate(self, code: str) -> Tuple[bool, Optional[str]]:
        """PlantUML 코드 문법 검증"""
        try:
            # 기본적인 문법 검증
            if not code.strip():
                return False, "Empty code"
            
            if "@startuml" not in code.lower() or "@enduml" not in code.lower():
                return False, "Missing @startuml or @enduml tags"
            
            # 실제 렌더링 테스트
            try:
                await self.render(code, "svg")
                return True, None
            except Exception as e:
                return False, str(e)
                
        except Exception as e:
            return False, f"Validation error: {str(e)}"
