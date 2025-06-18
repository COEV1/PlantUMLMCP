#!/usr/bin/env python3
"""
PlantUMLMCP 시작 스크립트
백엔드와 프론트엔드 서버를 동시에 시작합니다.
"""

import os
import sys
import subprocess
import platform
import signal
import time
import socket
from pathlib import Path
import json

class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_colored(message, color=Colors.ENDC):
    print(f"{color}{message}{Colors.ENDC}")

def print_header(message):
    print_colored(f"\n{'='*50}", Colors.HEADER)
    print_colored(f"{message}", Colors.HEADER + Colors.BOLD)
    print_colored(f"{'='*50}", Colors.HEADER)

def get_venv_python():
    """가상환경의 Python 경로 반환"""
    system = platform.system().lower()
    if system == "windows":
        return Path("venv/Scripts/python.exe")
    else:
        return Path("venv/bin/python")

def check_installation():
    """설치 상태 확인"""
    print_colored("🔍 설치 상태 확인 중...", Colors.BLUE)
    
    # 가상환경 확인
    venv_path = Path("venv")
    if not venv_path.exists():
        print_colored("❌ 가상환경이 없습니다. install.py를 먼저 실행하세요.", Colors.FAIL)
        return False
    
    # Backend 폴더 확인
    backend_path = Path("backend")
    if not backend_path.exists():
        print_colored("❌ backend 폴더를 찾을 수 없습니다.", Colors.FAIL)
        return False
    
    # Frontend 빌드 확인
    frontend_dist = Path("frontend/dist")
    if not frontend_dist.exists():
        print_colored("❌ frontend 빌드가 없습니다. npm run build를 실행하세요.", Colors.FAIL)
        return False
    
    print_colored("✅ 설치 상태 정상", Colors.GREEN)
    return True

def check_port_available(port):
    """포트 사용 가능 여부 확인"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1)
        result = sock.connect_ex(('127.0.0.1', port))
        return result != 0

def kill_port_process(port):
    """특정 포트를 사용하는 프로세스 종료 (개선된 버전)"""
    try:
        # lsof 명령으로 포트 사용 프로세스 찾기
        result = subprocess.run(['lsof', '-ti', f':{port}'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            pids = result.stdout.strip().split('\n')
            for pid in pids:
                if pid.strip():
                    print_colored(f"🔄 포트 {port} 사용 중인 프로세스 {pid} 종료 중...", Colors.WARNING)
                    # 먼저 SIGTERM으로 우아한 종료 시도
                    subprocess.run(['kill', '-TERM', pid.strip()], 
                                 capture_output=True)
                    time.sleep(2)  # 종료 대기
                    
                    # 프로세스가 여전히 실행 중인지 확인
                    check_result = subprocess.run(['kill', '-0', pid.strip()], 
                                                capture_output=True)
                    if check_result.returncode == 0:
                        # 여전히 실행 중이면 강제 종료
                        subprocess.run(['kill', '-KILL', pid.strip()], 
                                     capture_output=True)
                        time.sleep(1)
            
            time.sleep(2)  # 전체 정리 완료 대기
            return True
    except Exception as e:
        print_colored(f"⚠️  프로세스 종료 중 오류: {e}", Colors.WARNING)
    return False

def ensure_port_available(port, service_name):
    """포트를 사용할 수 있도록 보장"""
    if check_port_available(port):
        return True
    
    print_colored(f"⚠️  포트 {port}이 이미 사용 중입니다 ({service_name})", Colors.WARNING)
    
    # 기존 프로세스 종료 시도
    if kill_port_process(port):
        if check_port_available(port):
            print_colored(f"✅ 포트 {port} 정리 완료", Colors.GREEN)
            return True
    
    print_colored(f"❌ 포트 {port} 정리 실패", Colors.FAIL)
    return False

def start_backend():
    """백엔드 서버 시작"""
    print_colored("🚀 Backend 서버 시작 중...", Colors.BLUE)
    
    # 포트 8101 사용 가능 확인
    if not ensure_port_available(8101, "Backend"):
        return None
    
    python_path = get_venv_python()
    backend_script = Path("backend/main.py")
    
    if not backend_script.exists():
        print_colored("❌ backend/main.py를 찾을 수 없습니다.", Colors.FAIL)
        return None
    
    # 백엔드 서버 시작
    cmd = [str(python_path), str(backend_script)]
    try:
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # 서버 시작 대기
        time.sleep(3)
        
        if process.poll() is None:
            print_colored("✅ Backend 서버 시작됨 (PID: {})".format(process.pid), Colors.GREEN)
            print_colored("   🌐 Backend URL: http://localhost:8101", Colors.GREEN)
            print_colored("   📚 API 문서:   http://localhost:8101/docs", Colors.GREEN)
            return process
        else:
            stdout, stderr = process.communicate()
            print_colored("❌ Backend 서버 시작 실패", Colors.FAIL)
            print_colored(f"오류: {stderr}", Colors.FAIL)
            return None
            
    except Exception as e:
        print_colored(f"❌ Backend 서버 시작 오류: {e}", Colors.FAIL)
        return None

def start_frontend_dev():
    """프론트엔드 개발 서버 시작"""
    print_colored("🎨 Frontend 개발 서버 시작 중...", Colors.BLUE)
    
    # 포트 5173 사용 가능 확인
    if not ensure_port_available(5173, "Frontend"):
        print_colored("⚠️  포트 5173을 정리할 수 없지만 계속 진행합니다", Colors.WARNING)
    
    frontend_path = Path("frontend")
    if not frontend_path.exists():
        print_colored("❌ frontend 폴더를 찾을 수 없습니다.", Colors.FAIL)
        return None
    
    # 현재 디렉토리 저장
    original_dir = os.getcwd()
    
    try:
        os.chdir(frontend_path)
        
        process = subprocess.Popen(
            ["npm", "run", "dev"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # 서버 시작 대기
        time.sleep(5)
        
        os.chdir(original_dir)
        
        if process.poll() is None:
            print_colored("✅ Frontend 개발 서버 시작됨 (PID: {})".format(process.pid), Colors.GREEN)
            print_colored("   🌐 Frontend URL: http://localhost:5173", Colors.GREEN)
            return process
        else:
            stdout, stderr = process.communicate()
            print_colored("❌ Frontend 서버 시작 실패", Colors.FAIL)
            print_colored(f"오류: {stderr}", Colors.FAIL)
            return None
            
    except Exception as e:
        os.chdir(original_dir)
        print_colored(f"❌ Frontend 서버 시작 오류: {e}", Colors.FAIL)
        return None

def start_production():
    """프로덕션 모드로 시작 (통합 서버)"""
    print_colored("🏭 프로덕션 모드로 시작 중...", Colors.BLUE)
    
    python_path = get_venv_python()
    backend_script = Path("backend/main.py")
    
    # 프로덕션 환경 변수 설정
    env = os.environ.copy()
    env['NODE_ENV'] = 'production'
    env['SERVE_STATIC'] = 'true'
    
    try:
        process = subprocess.Popen(
            [str(python_path), str(backend_script), "--prod"],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        time.sleep(3)
        
        if process.poll() is None:
            print_colored("✅ 프로덕션 서버 시작됨 (PID: {})".format(process.pid), Colors.GREEN)
            print_colored("   🌐 애플리케이션: http://localhost:8101", Colors.GREEN)
            print_colored("   📚 API 문서:     http://localhost:8101/docs", Colors.GREEN)
            return process
        else:
            stdout, stderr = process.communicate()
            print_colored("❌ 프로덕션 서버 시작 실패", Colors.FAIL)
            print_colored(f"오류: {stderr}", Colors.FAIL)
            return None
            
    except Exception as e:
        print_colored(f"❌ 프로덕션 서버 시작 오류: {e}", Colors.FAIL)
        return None

def signal_handler(signum, frame):
    """시그널 핸들러"""
    print_colored("\n⚠️  서버 종료 중...", Colors.WARNING)
    sys.exit(0)

def main():
    """메인 실행 함수"""
    print_header("PlantUMLMCP 서버 시작")
    
    # 시그널 핸들러 등록
    signal.signal(signal.SIGINT, signal_handler)
    
    # 설치 상태 확인
    if not check_installation():
        print_colored("\n💡 먼저 다음 명령을 실행하세요:", Colors.BLUE)
        print_colored("   python scripts/install.py", Colors.GREEN)
        sys.exit(1)
    
    # 실행 모드 선택
    mode = "dev"
    if len(sys.argv) > 1:
        mode = sys.argv[1]
    
    processes = []
    
    try:
        if mode == "prod" or mode == "production":
            # 프로덕션 모드
            process = start_production()
            if process:
                processes.append(process)
            else:
                sys.exit(1)
        else:
            # 개발 모드 (기본)
            print_colored("🔧 개발 모드로 시작합니다", Colors.BLUE)
            
            # Backend 시작
            backend_process = start_backend()
            if backend_process:
                processes.append(backend_process)
            else:
                sys.exit(1)
            
            # Frontend 시작
            frontend_process = start_frontend_dev()
            if frontend_process:
                processes.append(frontend_process)
            else:
                # Backend만 실행 중이므로 종료
                backend_process.terminate()
                sys.exit(1)
        
        # 성공 메시지
        print_header("🎉 PlantUMLMCP 서버 실행 중!")
        print_colored("   종료하려면 Ctrl+C를 누르세요", Colors.BLUE)
        
        # 프로세스 대기
        for process in processes:
            process.wait()
            
    except KeyboardInterrupt:
        print_colored("\n⚠️  서버 종료 중...", Colors.WARNING)
    except Exception as e:
        print_colored(f"\n❌ 오류 발생: {e}", Colors.FAIL)
    finally:
        # 모든 프로세스 종료
        for process in processes:
            try:
                process.terminate()
                process.wait(timeout=5)
            except:
                process.kill()
        
        print_colored("✅ 모든 서버가 종료되었습니다", Colors.GREEN)

if __name__ == "__main__":
    main()
