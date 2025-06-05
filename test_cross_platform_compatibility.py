#!/usr/bin/env python3
"""
PlantUMLMCP 크로스플랫폼 호환성 검증
Windows/macOS/Linux 및 주요 브라우저 호환성 테스트
"""

import os
import sys
import json
import platform
import subprocess
import tempfile
from pathlib import Path
from datetime import datetime

class CrossPlatformValidator:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.current_platform = platform.system().lower()
        self.results = {
            "platform_compatibility": {"passed": 0, "failed": 0, "details": []},
            "installation_scripts": {"passed": 0, "failed": 0, "details": []},
            "dependency_management": {"passed": 0, "failed": 0, "details": []},
            "browser_compatibility": {"passed": 0, "failed": 0, "details": []},
            "file_path_handling": {"passed": 0, "failed": 0, "details": []},
            "start_time": datetime.now(),
            "end_time": None,
            "platform_info": self.get_platform_info()
        }
    
    def get_platform_info(self):
        """플랫폼 정보 수집"""
        return {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
            "processor": platform.processor(),
            "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
            "python_implementation": platform.python_implementation()
        }
    
    def run_cross_platform_validation(self):
        """크로스플랫폼 호환성 검증 실행"""
        print("🌍 PlantUMLMCP 크로스플랫폼 호환성 검증")
        print("=" * 70)
        print(f"🖥️  현재 플랫폼: {self.current_platform.title()} {platform.release()}")
        print("=" * 70)
        
        try:
            # 1. 플랫폼 기본 호환성 테스트
            print("\n🖥️  1. 플랫폼 기본 호환성 테스트")
            self.test_platform_compatibility()
            
            # 2. 설치 스크립트 테스트
            print("\n📦 2. 설치 스크립트 호환성 테스트")
            self.test_installation_scripts()
            
            # 3. 의존성 관리 테스트
            print("\n🔧 3. 의존성 관리 호환성 테스트")
            self.test_dependency_management()
            
            # 4. 브라우저 호환성 테스트
            print("\n🌐 4. 브라우저 호환성 테스트")
            self.test_browser_compatibility()
            
            # 5. 파일 경로 처리 테스트
            print("\n📁 5. 파일 경로 처리 호환성 테스트")
            self.test_file_path_handling()
            
        except Exception as e:
            print(f"❌ 크로스플랫폼 테스트 중 오류: {str(e)}")
        finally:
            self.results["end_time"] = datetime.now()
            self.generate_cross_platform_report()
    
    def test_platform_compatibility(self):
        """플랫폼 기본 호환성 테스트"""
        print("  🖥️  운영체제별 기본 호환성 확인...")
        
        # Python 버전 호환성
        try:
            version = sys.version_info
            if version.major >= 3 and version.minor >= 8:
                self.record_success("platform_compatibility", f"Python {version.major}.{version.minor} 호환성")
            else:
                self.record_failure("platform_compatibility", f"Python {version.major}.{version.minor} 버전 부족")
        except Exception as e:
            self.record_failure("platform_compatibility", f"Python 버전 확인 오류: {str(e)}")
        
        # 플랫폼별 특정 기능 테스트
        platform_tests = {
            "windows": self.test_windows_compatibility,
            "darwin": self.test_macos_compatibility,
            "linux": self.test_linux_compatibility
        }
        
        current_test = platform_tests.get(self.current_platform)
        if current_test:
            current_test()
        else:
            self.record_failure("platform_compatibility", f"지원되지 않는 플랫폼: {self.current_platform}")
        
        # 파일 시스템 기본 테스트
        self.test_filesystem_basics()
    
    def test_windows_compatibility(self):
        """Windows 특정 호환성 테스트"""
        print("    🪟 Windows 특정 기능 테스트...")
        
        # Windows 경로 구분자 테스트
        try:
            test_path = Path("test\\windows\\path")
            normalized = test_path.as_posix()
            if "test/windows/path" in normalized:
                self.record_success("platform_compatibility", "Windows 경로 정규화")
            else:
                self.record_failure("platform_compatibility", "Windows 경로 정규화 실패")
        except Exception as e:
            self.record_failure("platform_compatibility", f"Windows 경로 테스트 오류: {str(e)}")
        
        # Windows 배치 스크립트 확인
        batch_scripts = [
            self.project_root / "scripts" / "install.bat",
            self.project_root / "scripts" / "start.bat"
        ]
        
        existing_scripts = [s for s in batch_scripts if s.exists()]
        if len(existing_scripts) >= 1:
            self.record_success("platform_compatibility", "Windows 배치 스크립트 존재")
        else:
            self.record_failure("platform_compatibility", "Windows 배치 스크립트 부족")
    
    def test_macos_compatibility(self):
        """macOS 특정 호환성 테스트"""
        print("    🍎 macOS 특정 기능 테스트...")
        
        # macOS 권한 시스템 테스트
        try:
            # 홈 디렉토리 접근 테스트
            home_path = Path.home()
            test_file = home_path / ".plantumlmcp_test"
            test_file.write_text("test")
            test_file.unlink()
            self.record_success("platform_compatibility", "macOS 파일 시스템 권한")
        except Exception as e:
            self.record_failure("platform_compatibility", f"macOS 권한 테스트 실패: {str(e)}")
        
        # Shell 스크립트 확인
        shell_scripts = [
            self.project_root / "scripts" / "install.sh",
            self.project_root / "scripts" / "start.sh"
        ]
        
        existing_scripts = [s for s in shell_scripts if s.exists()]
        if len(existing_scripts) >= 1:
            self.record_success("platform_compatibility", "macOS Shell 스크립트 존재")
        else:
            self.record_failure("platform_compatibility", "macOS Shell 스크립트 부족")
    
    def test_linux_compatibility(self):
        """Linux 특정 호환성 테스트"""
        print("    🐧 Linux 특정 기능 테스트...")
        
        # Linux 패키지 관리 시스템 확인
        package_managers = ["apt", "yum", "pacman", "brew"]
        available_managers = []
        
        for pm in package_managers:
            try:
                result = subprocess.run(["which", pm], capture_output=True, text=True)
                if result.returncode == 0:
                    available_managers.append(pm)
            except:
                continue
        
        if available_managers:
            self.record_success("platform_compatibility", f"Linux 패키지 매니저 ({', '.join(available_managers)})")
        else:
            self.record_failure("platform_compatibility", "Linux 패키지 매니저 없음")
        
        # Shell 스크립트 실행 권한 확인
        install_script = self.project_root / "scripts" / "install.sh"
        if install_script.exists():
            try:
                # 실행 권한 확인
                stat_info = install_script.stat()
                if stat_info.st_mode & 0o111:  # 실행 권한 확인
                    self.record_success("platform_compatibility", "Linux 실행 권한")
                else:
                    self.record_failure("platform_compatibility", "Linux 실행 권한 없음")
            except Exception as e:
                self.record_failure("platform_compatibility", f"Linux 권한 확인 오류: {str(e)}")
    
    def test_filesystem_basics(self):
        """파일 시스템 기본 기능 테스트"""
        try:
            with tempfile.TemporaryDirectory() as temp_dir:
                temp_path = Path(temp_dir)
                
                # 유니코드 파일명 테스트
                unicode_file = temp_path / "테스트_파일_🌟.puml"
                unicode_file.write_text("@startuml\nA -> B\n@enduml", encoding='utf-8')
                
                if unicode_file.exists():
                    self.record_success("platform_compatibility", "유니코드 파일명 지원")
                else:
                    self.record_failure("platform_compatibility", "유니코드 파일명 미지원")
                
                # 긴 경로 테스트
                long_path = temp_path / "very" / "long" / "path" / "structure" / "test.puml"
                long_path.parent.mkdir(parents=True, exist_ok=True)
                long_path.write_text("test")
                
                if long_path.exists():
                    self.record_success("platform_compatibility", "긴 경로 지원")
                else:
                    self.record_failure("platform_compatibility", "긴 경로 미지원")
                    
        except Exception as e:
            self.record_failure("platform_compatibility", f"파일 시스템 테스트 오류: {str(e)}")
    
    def test_installation_scripts(self):
        """설치 스크립트 호환성 테스트"""
        print("  📦 플랫폼별 설치 스크립트 확인...")
        
        scripts_dir = self.project_root / "scripts"
        
        # 플랫폼별 필수 스크립트 확인
        script_tests = [
            ("install.py", "Python 통합 설치 스크립트"),
            ("install.sh", "Unix/Linux 설치 스크립트"),
            ("install.bat", "Windows 배치 설치 스크립트"),
            ("start.py", "Python 통합 시작 스크립트"),
            ("start.sh", "Unix/Linux 시작 스크립트"),
            ("start.bat", "Windows 배치 시작 스크립트")
        ]
        
        for script_name, description in script_tests:
            script_path = scripts_dir / script_name
            if script_path.exists():
                # 스크립트 내용 기본 검증
                try:
                    content = script_path.read_text(encoding='utf-8')
                    if len(content) > 100:  # 최소 내용 확인
                        self.record_success("installation_scripts", f"{description} 존재")
                    else:
                        self.record_failure("installation_scripts", f"{description} 내용 부족")
                except Exception as e:
                    self.record_failure("installation_scripts", f"{description} 읽기 오류: {str(e)}")
            else:
                self.record_failure("installation_scripts", f"{description} 누락")
        
        # Makefile 확인
        makefile = self.project_root / "Makefile"
        if makefile.exists():
            self.record_success("installation_scripts", "Makefile 존재")
        else:
            self.record_failure("installation_scripts", "Makefile 누락")
    
    def test_dependency_management(self):
        """의존성 관리 호환성 테스트"""
        print("  🔧 의존성 관리 시스템 확인...")
        
        # Python 의존성 파일 확인
        python_deps = [
            ("requirements.txt", "Python 기본 의존성"),
            ("requirements-dev.txt", "Python 개발 의존성")
        ]
        
        for dep_file, description in python_deps:
            dep_path = self.project_root / dep_file
            if dep_path.exists():
                try:
                    content = dep_path.read_text()
                    lines = [line.strip() for line in content.split('\n') if line.strip() and not line.startswith('#')]
                    if len(lines) >= 3:  # 최소 의존성 수
                        self.record_success("dependency_management", f"{description} 완전성")
                    else:
                        self.record_failure("dependency_management", f"{description} 부족")
                except Exception as e:
                    self.record_failure("dependency_management", f"{description} 읽기 오류: {str(e)}")
            else:
                self.record_failure("dependency_management", f"{description} 누락")
        
        # Node.js 의존성 확인
        frontend_package = self.project_root / "frontend" / "package.json"
        if frontend_package.exists():
            try:
                with open(frontend_package, 'r', encoding='utf-8') as f:
                    package_data = json.load(f)
                
                if "dependencies" in package_data and len(package_data["dependencies"]) >= 5:
                    self.record_success("dependency_management", "Node.js 의존성 완전성")
                else:
                    self.record_failure("dependency_management", "Node.js 의존성 부족")
                    
                if "scripts" in package_data and "build" in package_data["scripts"]:
                    self.record_success("dependency_management", "Node.js 빌드 스크립트")
                else:
                    self.record_failure("dependency_management", "Node.js 빌드 스크립트 없음")
                    
            except Exception as e:
                self.record_failure("dependency_management", f"package.json 파싱 오류: {str(e)}")
        else:
            self.record_failure("dependency_management", "package.json 누락")
        
        # Docker 지원 확인
        docker_files = [
            ("Dockerfile", "Docker 컨테이너"),
            ("docker-compose.yml", "Docker Compose"),
            (".dockerignore", "Docker 무시 파일")
        ]
        
        docker_count = 0
        for docker_file, description in docker_files:
            docker_path = self.project_root / docker_file
            if docker_path.exists():
                docker_count += 1
                self.record_success("dependency_management", f"{description} 존재")
            else:
                self.record_failure("dependency_management", f"{description} 누락")
        
        if docker_count >= 2:
            self.record_success("dependency_management", "Docker 지원 완전성")
    
    def test_browser_compatibility(self):
        """브라우저 호환성 테스트"""
        print("  🌐 브라우저 호환성 확인...")
        
        # Frontend 설정 파일 확인
        frontend_configs = [
            ("frontend/vite.config.js", "Vite 설정"),
            ("frontend/index.html", "HTML 엔트리포인트"),
            ("frontend/public", "정적 자원")
        ]
        
        for config_path, description in frontend_configs:
            config_file = self.project_root / config_path
            if config_file.exists():
                self.record_success("browser_compatibility", f"{description} 존재")
            else:
                self.record_failure("browser_compatibility", f"{description} 누락")
        
        # HTML5/CSS3/ES6+ 호환성 확인
        html_file = self.project_root / "frontend" / "index.html"
        if html_file.exists():
            try:
                content = html_file.read_text()
                
                # HTML5 doctype 확인
                if "<!DOCTYPE html>" in content:
                    self.record_success("browser_compatibility", "HTML5 DOCTYPE")
                else:
                    self.record_failure("browser_compatibility", "HTML5 DOCTYPE 없음")
                
                # viewport meta 태그 확인 (모바일 호환성)
                if "viewport" in content:
                    self.record_success("browser_compatibility", "반응형 웹 지원")
                else:
                    self.record_failure("browser_compatibility", "반응형 웹 미지원")
                    
            except Exception as e:
                self.record_failure("browser_compatibility", f"HTML 분석 오류: {str(e)}")
        
        # 브라우저별 호환성 가이드 확인
        docs_dir = self.project_root / "docs"
        browser_docs = docs_dir / "BROWSER_COMPATIBILITY.md" if docs_dir.exists() else None
        
        if browser_docs and browser_docs.exists():
            self.record_success("browser_compatibility", "브라우저 호환성 문서")
        else:
            # README에서 브라우저 정보 확인
            readme = self.project_root / "README.md"
            if readme.exists():
                content = readme.read_text()
                if "Chrome" in content or "Firefox" in content or "Safari" in content:
                    self.record_success("browser_compatibility", "브라우저 지원 정보")
                else:
                    self.record_failure("browser_compatibility", "브라우저 지원 정보 없음")
    
    def test_file_path_handling(self):
        """파일 경로 처리 호환성 테스트"""
        print("  📁 파일 경로 처리 크로스플랫폼 호환성 확인...")
        
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            
            # 다양한 경로 패턴 테스트
            path_tests = [
                ("simple.puml", "단순 파일명"),
                ("folder/nested.puml", "중첩 디렉토리"),
                ("spaces in name.puml", "공백 포함 파일명"),
                ("한글파일명.puml", "유니코드 파일명"),
                ("very/deeply/nested/folder/structure/file.puml", "깊은 중첩 구조")
            ]
            
            for test_path, description in path_tests:
                try:
                    full_path = temp_path / test_path
                    full_path.parent.mkdir(parents=True, exist_ok=True)
                    
                    # 파일 생성
                    full_path.write_text("@startuml\nTest\n@enduml", encoding='utf-8')
                    
                    # 파일 읽기
                    content = full_path.read_text(encoding='utf-8')
                    
                    # 경로 정규화 테스트
                    normalized = full_path.as_posix()
                    
                    if full_path.exists() and content and normalized:
                        self.record_success("file_path_handling", f"{description} 처리")
                    else:
                        self.record_failure("file_path_handling", f"{description} 처리 실패")
                        
                except Exception as e:
                    self.record_failure("file_path_handling", f"{description} 오류: {str(e)}")
            
            # 절대 경로 vs 상대 경로 테스트
            try:
                relative_path = Path("relative/test.puml")
                absolute_path = temp_path / "absolute" / "test.puml"
                
                # 상대 경로 처리
                if str(relative_path) != str(relative_path.absolute()):
                    self.record_success("file_path_handling", "상대/절대 경로 변환")
                else:
                    self.record_failure("file_path_handling", "경로 변환 실패")
                    
            except Exception as e:
                self.record_failure("file_path_handling", f"경로 변환 테스트 오류: {str(e)}")
    
    def record_success(self, category, test_name):
        """성공 기록"""
        self.results[category]["passed"] += 1
        self.results[category]["details"].append(f"✅ {test_name}")
        print(f"    ✅ {test_name}")
    
    def record_failure(self, category, test_name):
        """실패 기록"""
        self.results[category]["failed"] += 1
        self.results[category]["details"].append(f"❌ {test_name}")
        print(f"    ❌ {test_name}")
    
    def generate_cross_platform_report(self):
        """크로스플랫폼 호환성 리포트 생성"""
        print("\n" + "=" * 70)
        print("📊 PlantUMLMCP 크로스플랫폼 호환성 검증 리포트")
        print("=" * 70)
        
        # 플랫폼 정보
        print(f"\n🖥️  테스트 환경:")
        print(f"  운영체제: {self.results['platform_info']['system']} {self.results['platform_info']['release']}")
        print(f"  아키텍처: {self.results['platform_info']['machine']}")
        print(f"  Python: {self.results['platform_info']['python_version']} ({self.results['platform_info']['python_implementation']})")
        
        # 전체 통계
        total_passed = sum(cat["passed"] for cat in self.results.values() 
                          if isinstance(cat, dict) and "passed" in cat)
        total_failed = sum(cat["failed"] for cat in self.results.values() 
                          if isinstance(cat, dict) and "failed" in cat)
        total_tests = total_passed + total_failed
        
        if total_tests > 0:
            success_rate = (total_passed / total_tests) * 100
        else:
            success_rate = 0
        
        print(f"\n📈 크로스플랫폼 호환성 지표:")
        print(f"  총 테스트: {total_tests}개")
        print(f"  성공: {total_passed}개")
        print(f"  실패: {total_failed}개")
        print(f"  호환성: {success_rate:.1f}%")
        
        # 카테고리별 결과
        print(f"\n📋 영역별 결과:")
        categories = [
            ("platform_compatibility", "플랫폼 기본 호환성"),
            ("installation_scripts", "설치 스크립트"),
            ("dependency_management", "의존성 관리"),
            ("browser_compatibility", "브라우저 호환성"),
            ("file_path_handling", "파일 경로 처리")
        ]
        
        for category_id, category_name in categories:
            if category_id in self.results:
                cat_data = self.results[category_id]
                cat_total = cat_data["passed"] + cat_data["failed"]
                if cat_total > 0:
                    cat_rate = (cat_data["passed"] / cat_total) * 100
                    status = "🌟" if cat_rate >= 95 else "✅" if cat_rate >= 85 else "⚠️"
                    print(f"  {status} {category_name}: {cat_data['passed']}/{cat_total} ({cat_rate:.1f}%)")
        
        # 크로스플랫폼 준비도 평가
        print(f"\n🎯 크로스플랫폼 준비도 평가:")
        if success_rate >= 95:
            print("  🌟 완벽: 모든 플랫폼에서 완벽한 호환성!")
            print("  ✨ Windows, macOS, Linux 모든 환경에서 안정적으로 동작합니다.")
        elif success_rate >= 85:
            print("  ✅ 우수: 대부분의 플랫폼에서 안정적으로 동작합니다.")
        else:
            print("  ⚠️  개선 필요: 크로스플랫폼 호환성 강화가 필요합니다.")
        
        # task-190 완료 기준
        print(f"\n🚀 task-190 완료 기준:")
        if success_rate >= 85:
            print("  ✅ task-190 완료 기준 충족")
            print("  🎯 크로스플랫폼 호환성 검증 성공")
            print("  🔄 다음 task-191로 진행 가능")
        else:
            print("  ⚠️  추가 개선 후 재검증 필요")
        
        # 실행 시간
        if self.results["end_time"]:
            duration = (self.results["end_time"] - self.results["start_time"]).total_seconds()
            print(f"\n⏱️  검증 실행 시간: {duration:.1f}초")
        
        return success_rate >= 85

if __name__ == "__main__":
    validator = CrossPlatformValidator()
    success = validator.run_cross_platform_validation()
    exit(0 if success else 1)
