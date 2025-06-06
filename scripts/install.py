#!/usr/bin/env python3
"""
PlantUMLMCP 자동 설치 스크립트
모든 플랫폼(Windows, macOS, Linux)에서 자동 설치를 지원합니다.
"""

import os
import sys
import subprocess
import platform
import shutil
from pathlib import Path
import urllib.request
import zipfile
import json

class Colors:
    """터미널 색상 정의"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_colored(message, color=Colors.ENDC):
    """색상이 있는 출력"""
    print(f"{color}{message}{Colors.ENDC}")

def print_header(message):
    """헤더 스타일 출력"""
    print_colored(f"\n{'='*50}", Colors.HEADER)
    print_colored(f"{message}", Colors.HEADER + Colors.BOLD)
    print_colored(f"{'='*50}", Colors.HEADER)

def run_command(command, shell=False, check=True):
    """명령어 실행"""
    try:
        if isinstance(command, str):
            result = subprocess.run(command, shell=True, check=check, 
                                  capture_output=True, text=True)
        else:
            result = subprocess.run(command, shell=shell, check=check,
                                  capture_output=True, text=True)
        return result
    except subprocess.CalledProcessError as e:
        print_colored(f"❌ 명령어 실행 실패: {command}", Colors.FAIL)
        print_colored(f"오류: {e.stderr}", Colors.FAIL)
        return None

def check_python():
    """Python 버전 확인"""
    print_colored("🐍 Python 버전 확인 중...", Colors.BLUE)
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_colored("❌ Python 3.8 이상이 필요합니다!", Colors.FAIL)
        print_colored(f"현재 버전: {version.major}.{version.minor}.{version.micro}", Colors.WARNING)
        return False
    
    print_colored(f"✅ Python {version.major}.{version.minor}.{version.micro} 확인됨", Colors.GREEN)
    return True

def check_node():
    """Node.js 버전 확인"""
    print_colored("📦 Node.js 확인 중...", Colors.BLUE)
    
    result = run_command(["node", "--version"], check=False)
    if result is None or result.returncode != 0:
        print_colored("❌ Node.js가 설치되지 않았습니다!", Colors.FAIL)
        print_colored("https://nodejs.org에서 Node.js 16+ 를 설치해주세요", Colors.WARNING)
        return False
    
    version = result.stdout.strip().replace('v', '')
    major_version = int(version.split('.')[0])
    
    if major_version < 16:
        print_colored(f"❌ Node.js 16 이상이 필요합니다! 현재: {version}", Colors.FAIL)
        return False
    
    print_colored(f"✅ Node.js {version} 확인됨", Colors.GREEN)
    return True

def check_java():
    """Java 설치 확인 및 자동 설치 제안"""
    print_colored("☕ Java 확인 중 (PlantUML 고급 기능용)...", Colors.BLUE)
    
    result = run_command(["java", "-version"], check=False)
    if result is None or result.returncode != 0:
        print_colored("⚠️  Java가 설치되지 않았습니다", Colors.WARNING)
        install_java_if_needed()
        return False
    
    # Java 버전 확인
    if result.stderr:
        version_output = result.stderr
    else:
        version_output = result.stdout
    
    print_colored(f"✅ Java 확인됨: {version_output.splitlines()[0]}", Colors.GREEN)
    return True

def install_java_if_needed():
    """운영체제별 Java 설치 가이드"""
    system = platform.system().lower()
    
    print_colored("\n🔧 PlantUML 최적 성능을 위해 Java 설치를 권장합니다", Colors.WARNING)
    
    if system == "darwin":  # macOS
        print_colored("📦 macOS Java 설치 방법:", Colors.BLUE)
        print_colored("   방법 1 (Homebrew): brew install openjdk@17", Colors.GREEN)
        print_colored("   방법 2 (직접 다운로드): https://adoptium.net/temurin/releases/", Colors.GREEN)
        print_colored("   설치 후 재실행해주세요", Colors.GREEN)
        
        # Homebrew가 있으면 자동 설치 제안
        brew_check = run_command(["which", "brew"], check=False)
        if brew_check and brew_check.returncode == 0:
            response = input("\n🤔 Homebrew로 자동 설치하시겠습니까? (y/N): ").lower()
            if response in ['y', 'yes']:
                print_colored("📦 Java 설치 중...", Colors.BLUE)
                result = run_command(["brew", "install", "openjdk@17"], check=False)
                if result and result.returncode == 0:
                    print_colored("✅ Java 설치 완료!", Colors.GREEN)
                    # PATH 설정 안내
                    print_colored("🔧 환경변수 설정:", Colors.BLUE)
                    print_colored('   echo "export PATH="/opt/homebrew/opt/openjdk@17/bin:$PATH"" >> ~/.zshrc', Colors.GREEN)
                    print_colored("   source ~/.zshrc", Colors.GREEN)
                else:
                    print_colored("❌ 자동 설치 실패. 수동 설치를 시도해주세요", Colors.FAIL)
    
    elif system == "windows":  # Windows
        print_colored("📦 Windows Java 설치 방법:", Colors.BLUE)
        print_colored("   방법 1 (winget): winget install EclipseAdoptium.Temurin.17.JDK", Colors.GREEN)
        print_colored("   방법 2 (직접 다운로드): https://adoptium.net/temurin/releases/", Colors.GREEN)
        print_colored("   방법 3 (Chocolatey): choco install temurin17", Colors.GREEN)
        print_colored("   설치 후 재실행해주세요", Colors.GREEN)
        
        # winget이 있으면 자동 설치 제안
        winget_check = run_command(["winget", "--version"], check=False)
        if winget_check and winget_check.returncode == 0:
            response = input("\n🤔 winget으로 자동 설치하시겠습니까? (y/N): ").lower()
            if response in ['y', 'yes']:
                print_colored("📦 Java 설치 중...", Colors.BLUE)
                result = run_command(["winget", "install", "EclipseAdoptium.Temurin.17.JDK"], check=False)
                if result and result.returncode == 0:
                    print_colored("✅ Java 설치 완료!", Colors.GREEN)
                    print_colored("🔄 시스템 재시작 또는 새 터미널에서 재실행해주세요", Colors.WARNING)
                else:
                    print_colored("❌ 자동 설치 실패. 수동 설치를 시도해주세요", Colors.FAIL)
    
    else:  # Linux
        print_colored("📦 Linux Java 설치 방법:", Colors.BLUE)
        print_colored("   Ubuntu/Debian: sudo apt install openjdk-17-jdk", Colors.GREEN)
        print_colored("   CentOS/RHEL: sudo yum install java-17-openjdk-devel", Colors.GREEN)
        print_colored("   Arch Linux: sudo pacman -S jdk17-openjdk", Colors.GREEN)
        print_colored("   설치 후 재실행해주세요", Colors.GREEN)

def install_plantuml():
    """PlantUML JAR 파일 다운로드 및 설정"""
    print_colored("🎨 PlantUML JAR 파일 설정 중...", Colors.BLUE)
    
    plantuml_dir = Path("plantuml")
    plantuml_dir.mkdir(exist_ok=True)
    
    plantuml_jar = plantuml_dir / "plantuml.jar"
    
    if plantuml_jar.exists():
        print_colored("✅ PlantUML JAR 파일이 이미 존재합니다", Colors.GREEN)
        return True
    
    try:
        print_colored("📥 PlantUML JAR 파일 다운로드 중...", Colors.BLUE)
        url = "https://github.com/plantuml/plantuml/releases/latest/download/plantuml.jar"
        
        # SSL 컨텍스트 설정 (macOS 인증서 문제 해결)
        import ssl
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        with urllib.request.urlopen(url, context=ssl_context) as response:
            with open(plantuml_jar, "wb") as f:
                shutil.copyfileobj(response, f)
        
        print_colored("✅ PlantUML JAR 파일 다운로드 완료", Colors.GREEN)
        
        # 실행 권한 설정 (Unix 계열)
        if platform.system().lower() != "windows":
            plantuml_jar.chmod(0o755)
        
        return True
        
    except Exception as e:
        print_colored(f"❌ PlantUML JAR 다운로드 실패: {e}", Colors.FAIL)
        
        # 대안: wget 또는 curl 사용 시도
        print_colored("🔄 대안 방법으로 다운로드 시도...", Colors.BLUE)
        
        # wget 시도
        result = run_command(["wget", "-O", str(plantuml_jar), url], check=False)
        if result and result.returncode == 0:
            print_colored("✅ wget으로 다운로드 완료", Colors.GREEN)
            return True
        
        # curl 시도
        result = run_command(["curl", "-L", "-o", str(plantuml_jar), url], check=False)
        if result and result.returncode == 0:
            print_colored("✅ curl로 다운로드 완료", Colors.GREEN)
            return True
        
        print_colored("수동으로 다음 URL에서 다운로드해주세요:", Colors.WARNING)
        print_colored("https://plantuml.com/download", Colors.WARNING)
        print_colored("다운로드한 파일을 plantuml/plantuml.jar로 저장해주세요", Colors.WARNING)
        return False

def create_venv():
    """Python 가상환경 생성"""
    print_colored("🔧 Python 가상환경 생성 중...", Colors.BLUE)
    
    venv_path = Path("venv")
    if venv_path.exists():
        print_colored("✅ 가상환경이 이미 존재합니다", Colors.GREEN)
        return True
    
    result = run_command([sys.executable, "-m", "venv", "venv"])
    if result is None:
        return False
    
    print_colored("✅ 가상환경 생성 완료", Colors.GREEN)
    return True

def get_venv_python():
    """가상환경의 Python 경로 반환"""
    system = platform.system().lower()
    if system == "windows":
        return Path("venv/Scripts/python.exe")
    else:
        return Path("venv/bin/python")

def get_venv_pip():
    """가상환경의 pip 경로 반환"""
    system = platform.system().lower()
    if system == "windows":
        return Path("venv/Scripts/pip.exe")
    else:
        return Path("venv/bin/pip")

def install_python_deps():
    """Python 의존성 설치"""
    print_colored("📦 Python 의존성 설치 중...", Colors.BLUE)
    
    pip_path = get_venv_pip()
    
    # pip 업그레이드
    result = run_command([str(pip_path), "install", "--upgrade", "pip"])
    if result is None:
        return False
    
    # requirements.txt 설치
    if Path("requirements.txt").exists():
        result = run_command([str(pip_path), "install", "-r", "requirements.txt"])
        if result is None:
            return False
        print_colored("✅ Python 의존성 설치 완료", Colors.GREEN)
    else:
        print_colored("❌ requirements.txt 파일을 찾을 수 없습니다", Colors.FAIL)
        return False
    
    return True

def install_node_deps():
    """Node.js 의존성 설치"""
    print_colored("📦 Node.js 의존성 설치 중...", Colors.BLUE)
    
    frontend_path = Path("frontend")
    if not frontend_path.exists():
        print_colored("❌ frontend 폴더를 찾을 수 없습니다", Colors.FAIL)
        return False
    
    # frontend 디렉토리로 이동하여 npm install
    os.chdir(frontend_path)
    
    result = run_command(["npm", "install"])
    if result is None:
        os.chdir("..")
        return False
    
    os.chdir("..")
    print_colored("✅ Node.js 의존성 설치 완료", Colors.GREEN)
    return True

def build_frontend():
    """Frontend 빌드"""
    print_colored("🏗️  Frontend 빌드 중...", Colors.BLUE)
    
    frontend_path = Path("frontend")
    os.chdir(frontend_path)
    
    result = run_command(["npm", "run", "build"])
    if result is None:
        os.chdir("..")
        return False
    
    os.chdir("..")
    print_colored("✅ Frontend 빌드 완료", Colors.GREEN)
    return True

def create_config():
    """설정 파일 생성"""
    print_colored("⚙️  설정 파일 생성 중...", Colors.BLUE)
    
    # 설치 정보 JSON
    config = {
        "version": "1.0.0",
        "install_date": "2025-06-06",
        "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
        "platform": platform.system(),
        "features": {
            "offline_mode": True,
            "java_support": check_java_installed(),
            "mcp_support": True,  # Phase 2 완료
            "ai_integration": True
        }
    }
    
    with open("config.json", "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    # .env 파일이 없으면 .env.example 복사
    if not Path(".env").exists() and Path(".env.example").exists():
        shutil.copy(".env.example", ".env")
        print_colored("✅ .env 파일 생성됨 (.env.example에서 복사)", Colors.GREEN)
    
    print_colored("✅ 설정 파일 생성 완료", Colors.GREEN)
    return True

def check_java_installed():
    """Java 설치 여부만 확인 (출력 없이)"""
    try:
        result = subprocess.run(["java", "-version"], 
                              capture_output=True, text=True, check=False)
        return result.returncode == 0
    except:
        return False

def verify_installation():
    """설치 검증"""
    print_colored("🔍 설치 검증 중...", Colors.BLUE)
    
    python_path = get_venv_python()
    
    # Backend 임포트 테스트
    test_script = """
try:
    import fastapi
    import uvicorn
    import plantuml
    print("✅ Backend 의존성 OK")
except ImportError as e:
    print(f"❌ Backend 의존성 오류: {e}")
    exit(1)
"""
    
    result = run_command([str(python_path), "-c", test_script])
    if result is None or result.returncode != 0:
        print_colored("❌ Backend 검증 실패", Colors.FAIL)
        return False
    
    # Frontend 빌드 파일 확인
    dist_path = Path("frontend/dist")
    if not dist_path.exists():
        print_colored("❌ Frontend 빌드 파일이 없습니다", Colors.FAIL)
        return False
    
    print_colored("✅ 설치 검증 완료", Colors.GREEN)
    return True

def print_success_message():
    """성공 메시지 출력"""
    print_header("🎉 PlantUMLMCP 설치 완료!")
    
    print_colored("\n🚀 서버 시작 방법:", Colors.BLUE)
    
    system = platform.system().lower()
    if system == "windows":
        print_colored("   venv\\Scripts\\activate", Colors.GREEN)
    else:
        print_colored("   source venv/bin/activate", Colors.GREEN)
    
    print_colored("   cd backend && python main.py &", Colors.GREEN)
    print_colored("   cd frontend && npm run dev", Colors.GREEN)
    
    print_colored("\n🌐 접속 주소:", Colors.BLUE)
    print_colored("   Frontend: http://localhost:5173", Colors.GREEN)
    print_colored("   Backend:  http://localhost:8000", Colors.GREEN)
    print_colored("   API Docs: http://localhost:8000/docs", Colors.GREEN)
    
    print_colored("\n📚 추가 정보:", Colors.BLUE)
    print_colored("   README.md:     프로젝트 개요", Colors.GREEN)
    print_colored("   docs/INSTALL.md: 상세 설치 가이드", Colors.GREEN)
    print_colored("   docs/USER_GUIDE.md: 사용법 가이드", Colors.GREEN)

def main():
    """메인 설치 함수"""
    print_header("PlantUMLMCP 자동 설치 시작")
    
    # 시스템 요구사항 확인
    if not check_python():
        sys.exit(1)
    
    if not check_node():
        sys.exit(1)
    
    check_java()  # 선택사항이므로 실패해도 계속 진행
    
    # 설치 단계
    steps = [
        ("가상환경 생성", create_venv),
        ("Python 의존성 설치", install_python_deps),
        ("Node.js 의존성 설치", install_node_deps),
        ("Frontend 빌드", build_frontend),
        ("PlantUML JAR 설치", install_plantuml),
        ("설정 파일 생성", create_config),
        ("설치 검증", verify_installation)
    ]
    
    for step_name, step_func in steps:
        print_colored(f"\n📋 {step_name}...", Colors.BLUE)
        if not step_func():
            print_colored(f"❌ {step_name} 실패", Colors.FAIL)
            sys.exit(1)
    
    print_success_message()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print_colored("\n\n⚠️  설치가 중단되었습니다", Colors.WARNING)
        sys.exit(1)
    except Exception as e:
        print_colored(f"\n❌ 예상치 못한 오류: {e}", Colors.FAIL)
        sys.exit(1)
