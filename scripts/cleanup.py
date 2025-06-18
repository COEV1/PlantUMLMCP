#!/usr/bin/env python3
"""
PlantUMLMCP 프로세스 정리 스크립트
실행 중인 PlantUMLMCP 관련 프로세스들을 안전하게 정리합니다.
"""

import os
import sys
import subprocess
import signal
import time
import socket
from pathlib import Path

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

def check_port_in_use(port):
    """포트 사용 여부 확인"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex(('127.0.0.1', port))
            return result == 0
    except Exception:
        return False

def get_processes_using_port(port):
    """특정 포트를 사용하는 프로세스 PID 목록 반환"""
    try:
        result = subprocess.run(['lsof', '-ti', f':{port}'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            pids = [pid.strip() for pid in result.stdout.strip().split('\n') if pid.strip()]
            return pids
        return []
    except Exception:
        return []

def get_plantumlmcp_processes():
    """PlantUMLMCP 관련 프로세스 찾기"""
    processes = []
    
    # Python 프로세스들 (main.py, run_mcp_server.py 등)
    python_patterns = [
        "python.*main.py",
        "python.*run_mcp_server.py", 
        "python.*start.py",
        "PlantUMLMCP"
    ]
    
    for pattern in python_patterns:
        try:
            result = subprocess.run(['pgrep', '-f', pattern], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                pids = [pid.strip() for pid in result.stdout.strip().split('\n') if pid.strip()]
                processes.extend(pids)
        except Exception:
            continue
    
    # Node.js 프로세스들 (vite, frontend 서버)
    node_patterns = [
        "node.*vite",
        "node.*PlantUMLMCP"
    ]
    
    for pattern in node_patterns:
        try:
            result = subprocess.run(['pgrep', '-f', pattern], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                pids = [pid.strip() for pid in result.stdout.strip().split('\n') if pid.strip()]
                processes.extend(pids)
        except Exception:
            continue
    
    return list(set(processes))  # 중복 제거

def kill_process_gracefully(pid, timeout=5):
    """프로세스를 우아하게 종료"""
    try:
        # 프로세스 존재 확인
        subprocess.run(['kill', '-0', pid], check=True, capture_output=True)
        
        # SIGTERM으로 우아한 종료 시도
        subprocess.run(['kill', '-TERM', pid], capture_output=True)
        
        # 종료 대기
        for _ in range(timeout):
            try:
                subprocess.run(['kill', '-0', pid], check=True, capture_output=True)
                time.sleep(1)
            except subprocess.CalledProcessError:
                return True  # 프로세스가 종료됨
        
        # SIGKILL로 강제 종료
        subprocess.run(['kill', '-KILL', pid], capture_output=True)
        time.sleep(1)
        
        # 최종 확인
        try:
            subprocess.run(['kill', '-0', pid], check=True, capture_output=True)
            return False  # 여전히 실행 중
        except subprocess.CalledProcessError:
            return True  # 프로세스가 종료됨
            
    except subprocess.CalledProcessError:
        return True  # 프로세스가 이미 존재하지 않음
    except Exception:
        return False

def cleanup_ports():
    """포트별로 프로세스 정리"""
    ports_to_clean = [8101, 5173, 8001, 3001]
    cleaned_ports = []
    
    for port in ports_to_clean:
        if check_port_in_use(port):
            print_colored(f"🔍 포트 {port} 사용 중인 프로세스 확인 중...", Colors.BLUE)
            pids = get_processes_using_port(port)
            
            if pids:
                print_colored(f"   발견된 프로세스: {', '.join(pids)}", Colors.WARNING)
                
                for pid in pids:
                    print_colored(f"   프로세스 {pid} 종료 중...", Colors.WARNING)
                    if kill_process_gracefully(pid):
                        print_colored(f"   ✅ 프로세스 {pid} 종료 완료", Colors.GREEN)
                    else:
                        print_colored(f"   ❌ 프로세스 {pid} 종료 실패", Colors.FAIL)
                
                # 포트 재확인
                time.sleep(2)
                if not check_port_in_use(port):
                    cleaned_ports.append(port)
                    print_colored(f"✅ 포트 {port} 정리 완료", Colors.GREEN)
                else:
                    print_colored(f"❌ 포트 {port} 정리 실패", Colors.FAIL)
            else:
                print_colored(f"⚠️  포트 {port}: 프로세스를 찾을 수 없음", Colors.WARNING)
        else:
            print_colored(f"✅ 포트 {port}: 사용 중이지 않음", Colors.GREEN)
    
    return cleaned_ports

def cleanup_processes():
    """PlantUMLMCP 관련 프로세스 정리"""
    print_colored("🔍 PlantUMLMCP 관련 프로세스 검색 중...", Colors.BLUE)
    
    processes = get_plantumlmcp_processes()
    
    if not processes:
        print_colored("✅ PlantUMLMCP 관련 프로세스가 없습니다", Colors.GREEN)
        return []
    
    print_colored(f"   발견된 프로세스: {', '.join(processes)}", Colors.WARNING)
    
    killed_processes = []
    for pid in processes:
        print_colored(f"   프로세스 {pid} 종료 중...", Colors.WARNING)
        if kill_process_gracefully(pid):
            killed_processes.append(pid)
            print_colored(f"   ✅ 프로세스 {pid} 종료 완료", Colors.GREEN)
        else:
            print_colored(f"   ❌ 프로세스 {pid} 종료 실패", Colors.FAIL)
    
    return killed_processes

def cleanup_temp_files():
    """임시 파일 정리"""
    print_colored("🧹 임시 파일 정리 중...", Colors.BLUE)
    
    project_root = Path(__file__).parent.parent
    temp_patterns = [
        "*.log",
        "*.pid",
        "__pycache__",
        ".pytest_cache",
        "test_output/*.svg",
        "test_output/*.png"
    ]
    
    cleaned_files = []
    
    for pattern in temp_patterns:
        try:
            if pattern == "__pycache__":
                # __pycache__ 디렉토리 정리
                for pycache_dir in project_root.rglob("__pycache__"):
                    if pycache_dir.is_dir():
                        subprocess.run(['rm', '-rf', str(pycache_dir)], capture_output=True)
                        cleaned_files.append(str(pycache_dir))
            elif pattern == ".pytest_cache":
                # pytest 캐시 정리
                pytest_cache = project_root / ".pytest_cache"
                if pytest_cache.exists():
                    subprocess.run(['rm', '-rf', str(pytest_cache)], capture_output=True)
                    cleaned_files.append(str(pytest_cache))
            else:
                # 파일 패턴 정리
                for file_path in project_root.rglob(pattern):
                    if file_path.is_file():
                        file_path.unlink()
                        cleaned_files.append(str(file_path))
        except Exception as e:
            print_colored(f"   ⚠️  파일 정리 오류: {e}", Colors.WARNING)
    
    if cleaned_files:
        print_colored(f"✅ {len(cleaned_files)}개 임시 파일 정리 완료", Colors.GREEN)
    else:
        print_colored("✅ 정리할 임시 파일이 없습니다", Colors.GREEN)
    
    return cleaned_files

def main():
    """메인 함수"""
    print_colored("🧹 PlantUMLMCP 프로세스 정리 시작", Colors.HEADER + Colors.BOLD)
    print_colored("=" * 50, Colors.HEADER)
    
    try:
        # 1. 포트별 프로세스 정리
        print_colored("\n1️⃣ 포트 사용 프로세스 정리", Colors.BLUE + Colors.BOLD)
        cleaned_ports = cleanup_ports()
        
        # 2. PlantUMLMCP 관련 프로세스 정리  
        print_colored("\n2️⃣ PlantUMLMCP 프로세스 정리", Colors.BLUE + Colors.BOLD)
        killed_processes = cleanup_processes()
        
        # 3. 임시 파일 정리
        print_colored("\n3️⃣ 임시 파일 정리", Colors.BLUE + Colors.BOLD)
        cleaned_files = cleanup_temp_files()
        
        # 최종 요약
        print_colored("\n" + "=" * 50, Colors.HEADER)
        print_colored("🎉 정리 작업 완료!", Colors.GREEN + Colors.BOLD)
        print_colored(f"   📊 정리된 포트: {len(cleaned_ports)}개", Colors.GREEN)
        print_colored(f"   🔄 종료된 프로세스: {len(killed_processes)}개", Colors.GREEN)
        print_colored(f"   📁 정리된 파일: {len(cleaned_files)}개", Colors.GREEN)
        
        # 최종 포트 상태 확인
        print_colored("\n📋 포트 상태 확인:", Colors.BLUE)
        for port in [8101, 5173, 8001, 3001]:
            status = "사용 중" if check_port_in_use(port) else "사용 가능"
            color = Colors.WARNING if check_port_in_use(port) else Colors.GREEN
            print_colored(f"   포트 {port}: {status}", color)
        
    except KeyboardInterrupt:
        print_colored("\n⚠️  사용자에 의한 중단", Colors.WARNING)
    except Exception as e:
        print_colored(f"\n❌ 정리 작업 중 오류: {e}", Colors.FAIL)
        sys.exit(1)

if __name__ == "__main__":
    main()
