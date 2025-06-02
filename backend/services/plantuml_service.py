"""
PlantUML 처리 서비스 - 온라인/오프라인 모드 지원
"""

import asyncio
import tempfile
import os
import subprocess
import shutil
from pathlib import Path
from typing import Tuple, Optional, Union
import plantuml
from config import settings


class PlantUMLService:
    """PlantUML 다이어그램 생성 및 처리 서비스 - 하이브리드 모드"""
    
    def __init__(self):
        # 온라인 서버들 (우선순위)
        self.plantuml_server = plantuml.PlantUML(url='http://www.plantuml.com/plantuml/svg/')
        self.plantuml_png_server = plantuml.PlantUML(url='http://www.plantuml.com/plantuml/img/')
        self.plantuml_txt_server = plantuml.PlantUML(url='http://www.plantuml.com/plantuml/txt/')
        
        # 오프라인 모드 설정
        self.offline_mode = False
        self.plantuml_jar_path = self._find_plantuml_jar()
        self.java_path = self._find_java()
        
        # 임시 디렉토리
        self.temp_dir = Path(__file__).parent.parent / "temp"
        self.temp_dir.mkdir(exist_ok=True)
    
    def _find_plantuml_jar(self) -> Optional[Path]:
        """시스템에서 PlantUML JAR 파일 찾기"""
        possible_paths = [
            # macOS Homebrew
            "/opt/homebrew/Cellar/plantuml/*/libexec/plantuml.jar",
            "/usr/local/Cellar/plantuml/*/libexec/plantuml.jar",
            # Linux 패키지 매니저
            "/usr/share/plantuml/plantuml.jar",
            "/usr/local/share/plantuml/plantuml.jar",
            # 프로젝트 디렉토리
            str(Path(__file__).parent.parent / "plantuml.jar"),
            # 환경 변수
            os.environ.get("PLANTUML_JAR", "")
        ]
        
        import glob
        for pattern in possible_paths:
            if pattern:
                if "*" in pattern:
                    matches = glob.glob(pattern)
                    if matches:
                        return Path(matches[0])
                else:
                    jar_path = Path(pattern)
                    if jar_path.exists():
                        return jar_path
        return None
    
    def _find_java(self) -> Optional[str]:
        """Java 실행 파일 찾기"""
        java_candidates = ["java", "/usr/bin/java", "/opt/homebrew/bin/java"]
        for java_cmd in java_candidates:
            if shutil.which(java_cmd):
                return java_cmd
        return None
    
    def is_offline_capable(self) -> bool:
        """오프라인 모드 사용 가능 여부"""
        return self.plantuml_jar_path is not None and self.java_path is not None
    
    async def set_offline_mode(self, offline: bool = True):
        """오프라인 모드 설정"""
        if offline and not self.is_offline_capable():
            raise Exception("오프라인 모드를 사용할 수 없습니다. Java와 PlantUML JAR이 필요합니다.")
        self.offline_mode = offline
    
    async def test_engine(self) -> bool:
        """PlantUML 엔진 테스트"""
        try:
            test_code = "@startuml\nAlice -> Bob\n@enduml"
            result = await self.render(test_code, "svg")
            return result is not None and len(result) > 0
        except Exception:
            return False
    
    async def render(self, code: str, format: str = "svg") -> str:
        """PlantUML 코드를 지정된 형식으로 렌더링 - 하이브리드 모드"""
        try:
            # 오프라인 모드 우선 시도
            if self.offline_mode and self.is_offline_capable():
                return await self._render_offline(code, format)
            
            # 온라인 모드 시도
            try:
                return await self._render_online(code, format)
            except Exception as online_error:
                # 온라인 실패 시 오프라인 fallback
                if self.is_offline_capable():
                    print(f"온라인 렌더링 실패, 오프라인 모드로 전환: {online_error}")
                    return await self._render_offline(code, format)
                else:
                    raise online_error
            
        except Exception as e:
            raise Exception(f"Rendering failed: {str(e)}")
    
    async def _render_online(self, code: str, format: str) -> str:
        """온라인 PlantUML 서버를 통한 렌더링"""
        loop = asyncio.get_event_loop()
        
        if format == "svg":
            result = await loop.run_in_executor(None, self._render_svg_online, code)
        elif format == "png":
            result = await loop.run_in_executor(None, self._render_png_online, code)
        elif format == "txt":
            result = await loop.run_in_executor(None, self._render_txt_online, code)
        else:
            raise ValueError(f"Unsupported format: {format}")
        
        return result
    
    async def _render_offline(self, code: str, format: str) -> str:
        """로컬 PlantUML JAR을 통한 오프라인 렌더링"""
        if not self.is_offline_capable():
            raise Exception("오프라인 렌더링을 사용할 수 없습니다")
        
        loop = asyncio.get_event_loop()
        
        if format == "svg":
            result = await loop.run_in_executor(None, self._render_svg_offline, code)
        elif format == "png":
            result = await loop.run_in_executor(None, self._render_png_offline, code)
        elif format == "txt":
            result = await loop.run_in_executor(None, self._render_txt_offline, code)
        else:
            raise ValueError(f"Unsupported format: {format}")
        
        return result
    
    # 온라인 렌더링 메서드들
    def _render_svg_online(self, code: str) -> str:
        """온라인 SVG 렌더링"""
        result = self.plantuml_server.processes(code)
        if isinstance(result, bytes):
            return result.decode('utf-8')
        return result
    
    def _render_png_online(self, code: str) -> str:
        """온라인 PNG 렌더링 (Base64)"""
        import base64
        png_data = self.plantuml_png_server.processes(code)
        return base64.b64encode(png_data).decode('utf-8') if png_data else ""
    
    def _render_txt_online(self, code: str) -> str:
        """온라인 텍스트 렌더링"""
        try:
            result = self.plantuml_txt_server.processes(code)
            if isinstance(result, bytes):
                return result.decode('utf-8')
            return result
        except Exception:
            return f"PlantUML Code:\n{code}\n\n[ASCII diagram generation failed]"
    
    # 오프라인 렌더링 메서드들
    def _render_svg_offline(self, code: str) -> str:
        """오프라인 SVG 렌더링"""
        return self._execute_plantuml_jar(code, "svg")
    
    def _render_png_offline(self, code: str) -> str:
        """오프라인 PNG 렌더링"""
        import base64
        png_data = self._execute_plantuml_jar(code, "png", return_bytes=True)
        return base64.b64encode(png_data).decode('utf-8')
    
    def _render_txt_offline(self, code: str) -> str:
        """오프라인 텍스트 렌더링"""
        return self._execute_plantuml_jar(code, "txt")
    
    def _execute_plantuml_jar(self, code: str, format: str, return_bytes: bool = False) -> Union[str, bytes]:
        """PlantUML JAR 파일을 직접 실행하여 렌더링"""
        if not self.plantuml_jar_path or not self.java_path:
            raise Exception("PlantUML JAR 또는 Java가 설치되지 않았습니다")
        
        # 임시 파일 생성
        with tempfile.NamedTemporaryFile(mode='w', suffix='.puml', delete=False) as input_file:
            input_file.write(code)
            input_file_path = input_file.name
        
        try:
            # 출력 파일 경로
            output_base = input_file_path.replace('.puml', '')
            
            # 형식별 명령어 구성
            if format == "svg":
                cmd = [self.java_path, "-jar", str(self.plantuml_jar_path), "-tsvg", input_file_path]
                output_file = f"{output_base}.svg"
            elif format == "png":
                cmd = [self.java_path, "-jar", str(self.plantuml_jar_path), "-tpng", input_file_path]
                output_file = f"{output_base}.png"
            elif format == "txt":
                cmd = [self.java_path, "-jar", str(self.plantuml_jar_path), "-ttxt", input_file_path]
                output_file = f"{output_base}.txt"
            else:
                raise ValueError(f"지원하지 않는 형식: {format}")
            
            # PlantUML 실행
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=False,
                timeout=settings.PLANTUML_TIMEOUT
            )
            
            if result.returncode != 0:
                error_msg = result.stderr.decode('utf-8') if result.stderr else "Unknown error"
                raise Exception(f"PlantUML 실행 실패: {error_msg}")
            
            # 결과 파일 읽기
            output_path = Path(output_file)
            if not output_path.exists():
                raise Exception(f"출력 파일이 생성되지 않았습니다: {output_file}")
            
            if return_bytes:
                with open(output_path, 'rb') as f:
                    return f.read()
            else:
                with open(output_path, 'r', encoding='utf-8') as f:
                    return f.read()
                    
        finally:
            # 임시 파일 정리
            try:
                os.unlink(input_file_path)
                if 'output_path' in locals() and output_path.exists():
                    os.unlink(output_path)
            except:
                pass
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
    
    def get_engine_status(self) -> dict:
        """엔진 상태 정보 반환"""
        return {
            "offline_capable": self.is_offline_capable(),
            "offline_mode": self.offline_mode,
            "java_path": self.java_path,
            "plantuml_jar_path": str(self.plantuml_jar_path) if self.plantuml_jar_path else None,
            "online_servers": {
                "svg": "http://www.plantuml.com/plantuml/svg/",
                "png": "http://www.plantuml.com/plantuml/img/",
                "txt": "http://www.plantuml.com/plantuml/txt/"
            }
        }
    
    def get_supported_formats(self) -> list:
        """지원하는 출력 형식 목록"""
        return ["svg", "png", "txt"]
    
    async def download_plantuml_jar(self, target_path: Optional[Path] = None) -> bool:
        """PlantUML JAR 파일 다운로드 (오프라인 모드 준비)"""
        import urllib.request
        
        if target_path is None:
            target_path = Path(__file__).parent.parent / "plantuml.jar"
        
        try:
            plantuml_url = "https://github.com/plantuml/plantuml/releases/latest/download/plantuml.jar"
            urllib.request.urlretrieve(plantuml_url, target_path)
            self.plantuml_jar_path = target_path
            return True
        except Exception as e:
            print(f"PlantUML JAR 다운로드 실패: {e}")
            return False
