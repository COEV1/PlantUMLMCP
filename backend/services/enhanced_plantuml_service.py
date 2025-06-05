"""
강화된 PlantUML 처리 서비스 - 오류 처리 및 검증 개선
"""

import asyncio
import tempfile
import os
import subprocess
import shutil
import re
from pathlib import Path
from typing import Tuple, Optional, Union
import plantuml
from config import settings


class EnhancedPlantUMLService:
    """향상된 PlantUML 다이어그램 생성 및 처리 서비스"""
    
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

    async def validate_enhanced(self, code: str) -> Tuple[bool, dict]:
        """강화된 PlantUML 코드 문법 검증"""
        try:
            validation_result = {
                "valid": True,
                "errors": [],
                "warnings": [],
                "syntax_score": 100,
                "suggestions": [],
                "diagram_type": "unknown",
                "render_time": 0,
                "auto_fix_available": False
            }
            
            # 기본적인 문법 검증
            if not code.strip():
                validation_result["valid"] = False
                validation_result["errors"].append({
                    "id": "empty_code",
                    "type": "syntax",
                    "message": "코드가 비어있습니다",
                    "severity": "error",
                    "line": 1,
                    "column": 1,
                    "suggestion": "PlantUML 코드를 입력하세요",
                    "auto_fix": {
                        "available": True,
                        "description": "기본 다이어그램 템플릿 삽입",
                        "code": "@startuml\n' 여기에 다이어그램을 작성하세요\nAlice -> Bob: Hello\n@enduml"
                    }
                })
                return False, validation_result
            
            lines = code.split('\n')
            line_count = len(lines)
            
            # @startuml/@enduml 검증
            has_start = any("@startuml" in line.lower() for line in lines)
            has_end = any("@enduml" in line.lower() for line in lines)
            
            if not has_start:
                validation_result["valid"] = False
                validation_result["auto_fix_available"] = True
                validation_result["errors"].append({
                    "id": "missing_startuml",
                    "type": "syntax",
                    "message": "@startuml로 다이어그램을 시작해야 합니다",
                    "severity": "error",
                    "line": 1,
                    "column": 1,
                    "suggestion": "문서 맨 위에 @startuml을 추가하세요",
                    "auto_fix": {
                        "available": True,
                        "description": "@startuml 태그 자동 추가",
                        "code": f"@startuml\n{code}{'@enduml' if not has_end else ''}"
                    }
                })
            
            if not has_end:
                validation_result["valid"] = False
                validation_result["auto_fix_available"] = True
                validation_result["errors"].append({
                    "id": "missing_enduml",
                    "type": "syntax",
                    "message": "@enduml로 다이어그램을 종료해야 합니다",
                    "severity": "error",
                    "line": line_count,
                    "column": 1,
                    "suggestion": "문서 맨 아래에 @enduml을 추가하세요",
                    "auto_fix": {
                        "available": True,
                        "description": "@enduml 태그 자동 추가",
                        "code": f"{'@startuml' if not has_start else ''}\n{code}\n@enduml"
                    }
                })
            
            # 라인별 상세 문법 검증
            self._validate_line_by_line(lines, validation_result)
            
            # 전체 구조 검증
            self._validate_overall_structure(code, validation_result)
            
            # 다이어그램 타입 감지
            diagram_type = self._detect_diagram_type_enhanced(code)
            validation_result["diagram_type"] = diagram_type
            
            if diagram_type != "unknown":
                validation_result["suggestions"].append({
                    "type": "info",
                    "message": f"감지된 다이어그램 타입: {diagram_type}",
                    "severity": "info",
                    "icon": "📊"
                })
            
            # 실제 렌더링 테스트 (기본 구문이 유효한 경우에만)
            if validation_result["valid"] or (has_start and has_end):
                import time
                start_time = time.time()
                try:
                    await self.render(code, "svg")
                    render_time = time.time() - start_time
                    validation_result["render_time"] = round(render_time, 3)
                    validation_result["suggestions"].append({
                        "type": "success",
                        "message": f"렌더링 성공 ({render_time:.3f}초)",
                        "severity": "success",
                        "icon": "✅"
                    })
                except Exception as render_error:
                    validation_result["valid"] = False
                    validation_result["errors"].append({
                        "id": "render_error",
                        "type": "runtime",
                        "message": f"렌더링 실패: {str(render_error)}",
                        "severity": "error",
                        "line": 1,
                        "column": 1,
                        "suggestion": "PlantUML 문법을 확인하거나 다이어그램 타입을 명시하세요",
                        "details": str(render_error)
                    })
            
            # 성능 및 최적화 제안
            self._add_optimization_suggestions(code, validation_result)
            
            # 점수 계산
            error_count = len(validation_result["errors"])
            warning_count = len(validation_result["warnings"])
            validation_result["syntax_score"] = max(0, 100 - (error_count * 15) - (warning_count * 5))
            
            return validation_result["valid"], validation_result
                
        except Exception as e:
            error_result = {
                "valid": False,
                "errors": [{
                    "id": "validation_exception",
                    "type": "system",
                    "message": f"검증 중 시스템 오류 발생: {str(e)}",
                    "severity": "error",
                    "line": 1,
                    "column": 1,
                    "suggestion": "코드를 다시 확인하거나 페이지를 새로고침해보세요",
                    "details": str(e)
                }],
                "warnings": [],
                "syntax_score": 0,
                "suggestions": [],
                "diagram_type": "unknown",
                "render_time": 0,
                "auto_fix_available": False
            }
            return False, error_result
    
    def _validate_line_by_line(self, lines: list, validation_result: dict):
        """라인별 상세 문법 검증"""
        brace_count = 0
        
        for i, line in enumerate(lines):
            line_num = i + 1
            stripped = line.strip()
            
            if not stripped or stripped.startswith("'"):  # 빈 줄이나 주석 무시
                continue
            
            # 중괄호 카운팅
            brace_count += line.count('{') - line.count('}')
            
            # 문자열 검증 (닫히지 않은 따옴표)
            if stripped.count('"') % 2 != 0:
                validation_result["warnings"].append({
                    "id": f"unclosed_quote_{line_num}",
                    "type": "syntax",
                    "message": "닫히지 않은 따옴표가 있을 수 있습니다",
                    "severity": "warning",
                    "line": line_num,
                    "column": stripped.find('"') + 1,
                    "suggestion": "문자열을 따옴표로 닫아주세요",
                    "context": stripped
                })
            
            # 화살표 문법 검증
            invalid_arrows = re.findall(r'[<>]\s*-\s*[<>](?![->])', stripped)
            if invalid_arrows:
                validation_result["auto_fix_available"] = True
                validation_result["warnings"].append({
                    "id": f"invalid_arrow_{line_num}",
                    "type": "syntax",
                    "message": f"잘못된 화살표 문법: {invalid_arrows[0]}",
                    "severity": "warning",
                    "line": line_num,
                    "column": stripped.find(invalid_arrows[0]) + 1,
                    "suggestion": "->, <-, -->, <-- 등의 올바른 화살표를 사용하세요",
                    "context": stripped,
                    "auto_fix": {
                        "available": True,
                        "description": "화살표 문법 자동 수정",
                        "code": stripped.replace(invalid_arrows[0], "->")
                    }
                })
            
            # 색상 코드 검증
            color_patterns = re.findall(r'#[0-9A-Fa-f]{1,6}', stripped)
            for color in color_patterns:
                if len(color) != 7:  # #RRGGBB
                    validation_result["warnings"].append({
                        "id": f"invalid_color_{line_num}",
                        "type": "style",
                        "message": f"잘못된 색상 코드: {color}",
                        "severity": "warning",
                        "line": line_num,
                        "column": stripped.find(color) + 1,
                        "suggestion": "#RRGGBB 형식을 사용하세요 (예: #FF0000)",
                        "context": stripped
                    })
            
            # 키워드 검증
            self._validate_keywords(stripped, line_num, validation_result)
    
    def _validate_overall_structure(self, code: str, validation_result: dict):
        """전체 구조 검증"""
        # 중괄호 매칭 검증
        total_open = code.count('{')
        total_close = code.count('}')
        if total_open != total_close:
            validation_result["valid"] = False
            validation_result["errors"].append({
                "id": "brace_mismatch",
                "type": "syntax",
                "message": f"중괄호 개수가 맞지 않습니다 (열림: {total_open}, 닫힘: {total_close})",
                "severity": "error",
                "line": len(code.split('\n')),
                "column": 1,
                "suggestion": f"{'닫는' if total_open > total_close else '여는'} 중괄호 {abs(total_open - total_close)}개가 필요합니다"
            })
        
        # 빈 다이어그램 검증
        content_lines = [line.strip() for line in code.split('\n') 
                        if line.strip() and not line.strip().startswith('@') and not line.strip().startswith("'")]
        if len(content_lines) == 0:
            validation_result["warnings"].append({
                "id": "empty_diagram",
                "type": "content",
                "message": "다이어그램에 내용이 없습니다",
                "severity": "warning",
                "line": 1,
                "column": 1,
                "suggestion": "다이어그램 요소를 추가하세요"
            })
    
    def _validate_keywords(self, line: str, line_num: int, validation_result: dict):
        """키워드 및 문법 패턴 검증"""
        # 일반적인 오타 검증
        common_typos = {
            'partcipant': 'participant',
            'acivate': 'activate',
            'deacivate': 'deactivate',
            'calss': 'class',
            'interfce': 'interface'
        }
        
        for typo, correct in common_typos.items():
            if typo in line.lower():
                validation_result["auto_fix_available"] = True
                validation_result["warnings"].append({
                    "id": f"typo_{line_num}_{typo}",
                    "type": "spelling",
                    "message": f"오타 가능성: '{typo}' → '{correct}'",
                    "severity": "warning",
                    "line": line_num,
                    "column": line.lower().find(typo) + 1,
                    "suggestion": f"'{correct}'로 수정하세요",
                    "context": line,
                    "auto_fix": {
                        "available": True,
                        "description": f"오타 수정: {typo} → {correct}",
                        "code": line.replace(typo, correct)
                    }
                })
    
    def _detect_diagram_type_enhanced(self, code: str) -> str:
        """향상된 다이어그램 타입 감지"""
        code_lower = code.lower()
        
        # 시작 태그 기반 감지
        if '@startmindmap' in code_lower:
            return "mindmap"
        elif '@startgantt' in code_lower:
            return "gantt"
        elif '@startwbs' in code_lower:
            return "wbs"
        elif '@startjson' in code_lower:
            return "json"
        elif '@startyaml' in code_lower:
            return "yaml"
        
        # 키워드 기반 감지 (가중치 시스템)
        type_scores = {
            "class": 0, "sequence": 0, "state": 0, "component": 0,
            "usecase": 0, "activity": 0, "entity": 0, "object": 0
        }
        
        # 키워드별 점수 부여
        if any(keyword in code_lower for keyword in ['class ', 'interface ', 'abstract class', 'enum ', 'extends', 'implements']):
            type_scores["class"] += 3
        if any(keyword in code_lower for keyword in ['participant', 'actor', 'autonumber', 'activate', 'deactivate']):
            type_scores["sequence"] += 3
        if any(keyword in code_lower for keyword in ['state ', '[*]', 'state ', 'composite']):
            type_scores["state"] += 3
        if any(keyword in code_lower for keyword in ['component', 'package ', 'node ', 'cloud ', 'database']):
            type_scores["component"] += 3
        if any(keyword in code_lower for keyword in ['usecase', 'actor ', '<<', '>>']):
            type_scores["usecase"] += 3
        if any(keyword in code_lower for keyword in ['start', 'stop', 'if (', 'else', 'endif', 'while', 'endwhile']):
            type_scores["activity"] += 3
        if any(keyword in code_lower for keyword in ['entity ', 'table ', '||', '|o']):
            type_scores["entity"] += 3
        if any(keyword in code_lower for keyword in ['object ', ': ', 'map']):
            type_scores["object"] += 2
        
        # 화살표 패턴으로 추가 점수
        if '->' in code or '<-' in code:
            type_scores["sequence"] += 1
            type_scores["activity"] += 1
        if '-->' in code or '<--' in code:
            type_scores["state"] += 1
        
        # 최고 점수 타입 반환
        max_score = max(type_scores.values())
        if max_score > 0:
            return max(type_scores, key=type_scores.get)
        
        return "general"
    
    def _add_optimization_suggestions(self, code: str, validation_result: dict):
        """성능 및 최적화 제안 추가"""
        lines = code.split('\n')
        
        # 긴 다이어그램 경고
        if len(lines) > 100:
            validation_result["suggestions"].append({
                "type": "performance",
                "message": "다이어그램이 매우 큽니다. 여러 개로 분할을 고려해보세요",
                "severity": "info",
                "icon": "⚡"
            })
        
        # 색상 사용 제안
        if '#' not in code and 'color' not in code.lower():
            validation_result["suggestions"].append({
                "type": "enhancement",
                "message": "색상을 사용하여 다이어그램을 더 읽기 쉽게 만들 수 있습니다",
                "severity": "hint",
                "icon": "🎨"
            })
        
        # 주석 사용 제안
        comment_lines = [line for line in lines if line.strip().startswith("'")]
        if len(comment_lines) == 0 and len(lines) > 10:
            validation_result["suggestions"].append({
                "type": "documentation",
                "message": "주석을 추가하여 다이어그램을 문서화하는 것을 고려해보세요",
                "severity": "hint",
                "icon": "📝"
            })
    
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
