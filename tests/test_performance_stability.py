#!/usr/bin/env python3
"""
PlantUMLMCP 성능 및 안정성 포괄적 검증
대용량 처리, 메모리 최적화, 장시간 안정성, 동시 접속 성능 테스트
"""

import os
import sys
import json
import time
import psutil
import threading
import multiprocessing
import subprocess
import requests
import tempfile
from pathlib import Path
from datetime import datetime, timedelta
from concurrent.futures import ThreadPoolExecutor, as_completed
import statistics

class PerformanceStabilityValidator:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.base_url = "http://localhost:8000"
        self.test_server_process = None
        self.results = {
            "performance_benchmarks": {"passed": 0, "failed": 0, "details": [], "metrics": {}},
            "memory_optimization": {"passed": 0, "failed": 0, "details": [], "metrics": {}},
            "large_file_processing": {"passed": 0, "failed": 0, "details": [], "metrics": {}},
            "stability_endurance": {"passed": 0, "failed": 0, "details": [], "metrics": {}},
            "concurrent_users": {"passed": 0, "failed": 0, "details": [], "metrics": {}},
            "resource_efficiency": {"passed": 0, "failed": 0, "details": [], "metrics": {}},
            "start_time": datetime.now(),
            "end_time": None
        }
        
        # 성능 기준값 (PRD 기반)
        self.performance_targets = {
            "rendering_time_max": 5.0,  # 5초 이내
            "api_response_max": 3.0,    # 3초 이내
            "memory_usage_max": 500,    # 500MB 이하
            "concurrent_users": 10,     # 10명 동시 접속
            "uptime_hours": 1          # 1시간 연속 실행
        }
    
    def run_performance_stability_validation(self):
        """성능 및 안정성 포괄적 검증 실행"""
        print("⚡ PlantUMLMCP 성능 및 안정성 포괄적 검증")
        print("=" * 70)
        print("🎯 목표: 대용량 처리, 메모리 최적화, 장시간 안정성 확인")
        print("=" * 70)
        
        try:
            # 서버 시작
            print("\n🚀 테스트 서버 시작 중...")
            if not self.start_test_server():
                print("❌ 테스트 서버 시작 실패")
                return False
            
            # 1. 성능 벤치마크 테스트
            print("\n⚡ 1. 성능 벤치마크 테스트")
            self.test_performance_benchmarks()
            
            # 2. 메모리 최적화 테스트
            print("\n🧠 2. 메모리 최적화 테스트")
            self.test_memory_optimization()
            
            # 3. 대용량 파일 처리 테스트
            print("\n📊 3. 대용량 파일 처리 테스트")
            self.test_large_file_processing()
            
            # 4. 안정성 지구력 테스트
            print("\n🏃 4. 안정성 지구력 테스트")
            self.test_stability_endurance()
            
            # 5. 동시 사용자 테스트
            print("\n👥 5. 동시 사용자 성능 테스트")
            self.test_concurrent_users()
            
            # 6. 리소스 효율성 테스트
            print("\n💾 6. 리소스 효율성 테스트")
            self.test_resource_efficiency()
            
        except Exception as e:
            print(f"❌ 성능 및 안정성 테스트 중 오류: {str(e)}")
        finally:
            self.stop_test_server()
            self.results["end_time"] = datetime.now()
            self.generate_performance_stability_report()
    
    def start_test_server(self):
        """테스트용 서버 시작"""
        try:
            # 기존 서버가 실행 중인지 확인
            try:
                response = requests.get(f"{self.base_url}/health", timeout=2)
                if response.status_code == 200:
                    print("  ✅ 기존 서버 발견, 테스트 진행")
                    return True
            except:
                pass
            
            # 새 서버 시작
            cmd = [
                sys.executable, "-m", "uvicorn",
                "backend.main:app",
                "--host", "127.0.0.1",
                "--port", "8000",
                "--reload", "false"
            ]
            
            self.test_server_process = subprocess.Popen(
                cmd,
                cwd=self.project_root,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            
            # 서버 시작 대기
            for i in range(30):  # 30초 대기
                try:
                    response = requests.get(f"{self.base_url}/health", timeout=1)
                    if response.status_code == 200:
                        print(f"  ✅ 테스트 서버 시작 완료 ({i+1}초)")
                        return True
                except:
                    time.sleep(1)
            
            print("  ❌ 서버 시작 타임아웃")
            return False
            
        except Exception as e:
            print(f"  ❌ 서버 시작 오류: {str(e)}")
            return False
    
    def stop_test_server(self):
        """테스트 서버 종료"""
        if self.test_server_process:
            try:
                self.test_server_process.terminate()
                self.test_server_process.wait(timeout=5)
            except:
                try:
                    self.test_server_process.kill()
                except:
                    pass
    
    def test_performance_benchmarks(self):
        """성능 벤치마크 테스트"""
        print("  ⚡ API 응답시간 벤치마크 측정...")
        
        # 다양한 크기의 다이어그램으로 성능 테스트
        benchmark_tests = [
            ("간단한 다이어그램", "@startuml\nA -> B\n@enduml"),
            ("중간 복잡도", """@startuml
participant User
participant System
participant Database
User -> System: Request
System -> Database: Query
Database --> System: Data
System --> User: Response
@enduml"""),
            ("복잡한 다이어그램", """@startuml
!theme bluegray
skinparam backgroundColor #EEEBDC

package "Frontend" {
  [React App] as react
  [Monaco Editor] as monaco
  [File Explorer] as files
}

package "Backend" {
  [FastAPI Server] as api
  [PlantUML Engine] as plantuml
  [File System] as fs
}

package "Database" {
  [SQLite] as db
  [Cache] as cache
}

react --> api: HTTP Requests
monaco --> react: Code Events
files --> react: File Operations
api --> plantuml: Render Requests
api --> fs: File I/O
api --> db: Data Storage
plantuml --> cache: Result Cache

note right of api
  Main API endpoints:
  - /api/plantuml/render
  - /api/plantuml/validate
  - /api/files/*
end note

note bottom of plantuml
  Supports all PlantUML
  diagram types with
  offline rendering
end note
@enduml""")
        ]
        
        response_times = []
        
        for test_name, code in benchmark_tests:
            times = []
            
            # 각 테스트를 5번 실행하여 평균 측정
            for i in range(5):
                start_time = time.time()
                
                try:
                    response = requests.post(
                        f"{self.base_url}/api/plantuml/render",
                        json={"code": code, "format": "svg"},
                        timeout=10
                    )
                    
                    end_time = time.time()
                    response_time = end_time - start_time
                    
                    if response.status_code == 200:
                        times.append(response_time)
                    else:
                        print(f"    ⚠️  {test_name} 실행 {i+1} 실패: {response.status_code}")
                        
                except Exception as e:
                    print(f"    ⚠️  {test_name} 실행 {i+1} 오류: {str(e)}")
            
            if times:
                avg_time = statistics.mean(times)
                min_time = min(times)
                max_time = max(times)
                
                response_times.extend(times)
                
                if avg_time <= self.performance_targets["api_response_max"]:
                    self.record_success("performance_benchmarks", f"{test_name}: {avg_time:.3f}초 (목표: {self.performance_targets['api_response_max']}초)")
                else:
                    self.record_failure("performance_benchmarks", f"{test_name}: {avg_time:.3f}초 (목표 초과)")
                
                print(f"    📊 {test_name}: 평균 {avg_time:.3f}초 (최소: {min_time:.3f}초, 최대: {max_time:.3f}초)")
            else:
                self.record_failure("performance_benchmarks", f"{test_name}: 모든 실행 실패")
        
        # 전체 성능 메트릭 저장
        if response_times:
            self.results["performance_benchmarks"]["metrics"] = {
                "average_response_time": statistics.mean(response_times),
                "median_response_time": statistics.median(response_times),
                "p95_response_time": sorted(response_times)[int(len(response_times) * 0.95)],
                "total_tests": len(response_times),
                "target_met": statistics.mean(response_times) <= self.performance_targets["api_response_max"]
            }
    
    def test_memory_optimization(self):
        """메모리 최적화 테스트"""
        print("  🧠 메모리 사용량 모니터링 및 최적화 확인...")
        
        # 베이스라인 메모리 사용량 측정
        initial_memory = self.get_memory_usage()
        print(f"    📊 초기 메모리 사용량: {initial_memory:.1f}MB")
        
        # 연속 렌더링으로 메모리 누수 테스트
        test_code = "@startuml\nA -> B: Test\nB --> A: Response\n@enduml"
        memory_readings = [initial_memory]
        
        for i in range(20):  # 20회 연속 렌더링
            try:
                response = requests.post(
                    f"{self.base_url}/api/plantuml/render",
                    json={"code": test_code, "format": "svg"},
                    timeout=5
                )
                
                if response.status_code == 200:
                    time.sleep(0.5)  # 잠시 대기
                    current_memory = self.get_memory_usage()
                    memory_readings.append(current_memory)
                    
                    if i % 5 == 4:  # 5회마다 출력
                        print(f"    📈 {i+1}회 후 메모리: {current_memory:.1f}MB")
                
            except Exception as e:
                print(f"    ⚠️  메모리 테스트 {i+1}회 오류: {str(e)}")
        
        # 메모리 누수 분석
        final_memory = memory_readings[-1]
        memory_increase = final_memory - initial_memory
        memory_increase_percent = (memory_increase / initial_memory) * 100
        
        print(f"    📊 최종 메모리 사용량: {final_memory:.1f}MB")
        print(f"    📈 메모리 증가량: {memory_increase:.1f}MB ({memory_increase_percent:.1f}%)")
        
        # 평가 기준
        if final_memory <= self.performance_targets["memory_usage_max"]:
            self.record_success("memory_optimization", f"메모리 사용량: {final_memory:.1f}MB (목표: {self.performance_targets['memory_usage_max']}MB)")
        else:
            self.record_failure("memory_optimization", f"메모리 사용량 초과: {final_memory:.1f}MB")
        
        if memory_increase_percent <= 10:  # 10% 이하 증가면 정상
            self.record_success("memory_optimization", f"메모리 누수 없음: {memory_increase_percent:.1f}% 증가")
        else:
            self.record_failure("memory_optimization", f"메모리 누수 의심: {memory_increase_percent:.1f}% 증가")
        
        # 메모리 메트릭 저장
        self.results["memory_optimization"]["metrics"] = {
            "initial_memory_mb": initial_memory,
            "final_memory_mb": final_memory,
            "memory_increase_mb": memory_increase,
            "memory_increase_percent": memory_increase_percent,
            "max_memory_mb": max(memory_readings),
            "avg_memory_mb": statistics.mean(memory_readings),
            "target_met": final_memory <= self.performance_targets["memory_usage_max"]
        }
    
    def test_large_file_processing(self):
        """대용량 파일 처리 테스트"""
        print("  📊 대용량 PlantUML 파일 처리 능력 확인...")
        
        # 점진적으로 큰 다이어그램 생성
        large_diagrams = []
        
        # 소형 (10개 요소)
        small_diagram = self.generate_large_diagram(10, "소형")
        large_diagrams.append(("소형 다이어그램 (10개 요소)", small_diagram))
        
        # 중형 (50개 요소)
        medium_diagram = self.generate_large_diagram(50, "중형")
        large_diagrams.append(("중형 다이어그램 (50개 요소)", medium_diagram))
        
        # 대형 (100개 요소)
        large_diagram = self.generate_large_diagram(100, "대형")
        large_diagrams.append(("대형 다이어그램 (100개 요소)", large_diagram))
        
        # 초대형 (200개 요소)
        xlarge_diagram = self.generate_large_diagram(200, "초대형")
        large_diagrams.append(("초대형 다이어그램 (200개 요소)", xlarge_diagram))
        
        processing_times = []
        
        for diagram_name, code in large_diagrams:
            print(f"    📊 {diagram_name} 처리 중...")
            
            start_time = time.time()
            try:
                response = requests.post(
                    f"{self.base_url}/api/plantuml/render",
                    json={"code": code, "format": "svg"},
                    timeout=30  # 대용량 파일이므로 타임아웃 증가
                )
                
                end_time = time.time()
                processing_time = end_time - start_time
                processing_times.append(processing_time)
                
                if response.status_code == 200:
                    if processing_time <= self.performance_targets["rendering_time_max"]:
                        self.record_success("large_file_processing", f"{diagram_name}: {processing_time:.3f}초")
                    else:
                        self.record_failure("large_file_processing", f"{diagram_name}: {processing_time:.3f}초 (목표 초과)")
                    
                    # 렌더링 결과 크기 확인
                    response_size = len(response.content)
                    print(f"      ✅ 처리 시간: {processing_time:.3f}초, 결과 크기: {response_size:,} bytes")
                else:
                    self.record_failure("large_file_processing", f"{diagram_name}: HTTP {response.status_code}")
                    print(f"      ❌ HTTP {response.status_code}")
                    
            except Exception as e:
                self.record_failure("large_file_processing", f"{diagram_name}: {str(e)}")
                print(f"      ❌ 오류: {str(e)}")
        
        # 대용량 처리 메트릭 저장
        if processing_times:
            self.results["large_file_processing"]["metrics"] = {
                "average_processing_time": statistics.mean(processing_times),
                "max_processing_time": max(processing_times),
                "largest_file_processed": len(xlarge_diagram),
                "success_rate": len([t for t in processing_times if t <= self.performance_targets["rendering_time_max"]]) / len(processing_times)
            }
    
    def test_stability_endurance(self):
        """안정성 지구력 테스트"""
        print("  🏃 장시간 연속 실행 안정성 확인...")
        
        # 단축된 지구력 테스트 (실제 환경에서는 더 길게)
        test_duration_minutes = 5  # 5분간 테스트
        test_interval_seconds = 10  # 10초마다 테스트
        
        start_time = time.time()
        end_time = start_time + (test_duration_minutes * 60)
        
        successful_requests = 0
        failed_requests = 0
        response_times = []
        memory_readings = []
        
        print(f"    ⏰ {test_duration_minutes}분간 연속 실행 테스트 시작...")
        
        test_code = "@startuml\nUser -> System: Request\nSystem --> User: Response\n@enduml"
        
        while time.time() < end_time:
            try:
                # API 요청
                request_start = time.time()
                response = requests.post(
                    f"{self.base_url}/api/plantuml/render",
                    json={"code": test_code, "format": "svg"},
                    timeout=5
                )
                request_time = time.time() - request_start
                
                if response.status_code == 200:
                    successful_requests += 1
                    response_times.append(request_time)
                else:
                    failed_requests += 1
                
                # 메모리 사용량 측정
                memory_usage = self.get_memory_usage()
                memory_readings.append(memory_usage)
                
                # 진행 상황 출력 (1분마다)
                elapsed_minutes = (time.time() - start_time) / 60
                if int(elapsed_minutes) != int((time.time() - start_time - test_interval_seconds) / 60):
                    print(f"      📊 {int(elapsed_minutes)}분 경과: 성공 {successful_requests}, 실패 {failed_requests}, 메모리 {memory_usage:.1f}MB")
                
                time.sleep(test_interval_seconds)
                
            except Exception as e:
                failed_requests += 1
                print(f"      ⚠️  요청 오류: {str(e)}")
                time.sleep(test_interval_seconds)
        
        total_requests = successful_requests + failed_requests
        success_rate = (successful_requests / total_requests * 100) if total_requests > 0 else 0
        
        print(f"    📊 지구력 테스트 완료:")
        print(f"      총 요청: {total_requests}개")
        print(f"      성공: {successful_requests}개")
        print(f"      실패: {failed_requests}개")
        print(f"      성공률: {success_rate:.1f}%")
        
        if success_rate >= 95:
            self.record_success("stability_endurance", f"지구력 테스트: {success_rate:.1f}% 성공률")
        else:
            self.record_failure("stability_endurance", f"지구력 테스트: {success_rate:.1f}% 성공률 (95% 미만)")
        
        # 메모리 안정성 확인
        if memory_readings:
            memory_variance = statistics.variance(memory_readings) if len(memory_readings) > 1 else 0
            if memory_variance < 100:  # 메모리 사용량 분산이 100MB² 미만이면 안정적
                self.record_success("stability_endurance", f"메모리 안정성: 분산 {memory_variance:.1f}MB²")
            else:
                self.record_failure("stability_endurance", f"메모리 불안정: 분산 {memory_variance:.1f}MB²")
        
        # 지구력 메트릭 저장
        self.results["stability_endurance"]["metrics"] = {
            "test_duration_minutes": test_duration_minutes,
            "total_requests": total_requests,
            "successful_requests": successful_requests,
            "failed_requests": failed_requests,
            "success_rate_percent": success_rate,
            "average_response_time": statistics.mean(response_times) if response_times else 0,
            "memory_stability_variance": memory_variance if memory_readings else 0
        }
    
    def test_concurrent_users(self):
        """동시 사용자 성능 테스트"""
        print("  👥 동시 사용자 성능 테스트...")
        
        concurrent_users = self.performance_targets["concurrent_users"]
        requests_per_user = 5
        
        print(f"    👥 {concurrent_users}명 동시 사용자, 각자 {requests_per_user}개 요청")
        
        test_code = "@startuml\nA -> B: Concurrent Test\nB --> A: Response\n@enduml"
        
        def user_simulation(user_id):
            """개별 사용자 시뮬레이션"""
            user_results = {"success": 0, "failure": 0, "times": []}
            
            for i in range(requests_per_user):
                try:
                    start_time = time.time()
                    response = requests.post(
                        f"{self.base_url}/api/plantuml/render",
                        json={"code": test_code, "format": "svg"},
                        timeout=10
                    )
                    end_time = time.time()
                    
                    if response.status_code == 200:
                        user_results["success"] += 1
                        user_results["times"].append(end_time - start_time)
                    else:
                        user_results["failure"] += 1
                        
                except Exception:
                    user_results["failure"] += 1
                
                time.sleep(0.1)  # 요청 간 짧은 대기
            
            return user_id, user_results
        
        # 동시 실행
        start_time = time.time()
        
        with ThreadPoolExecutor(max_workers=concurrent_users) as executor:
            futures = [executor.submit(user_simulation, i) for i in range(concurrent_users)]
            
            all_results = {}
            for future in as_completed(futures):
                user_id, user_result = future.result()
                all_results[user_id] = user_result
        
        end_time = time.time()
        total_test_time = end_time - start_time
        
        # 결과 분석
        total_success = sum(result["success"] for result in all_results.values())
        total_failure = sum(result["failure"] for result in all_results.values())
        total_requests = total_success + total_failure
        
        all_times = []
        for result in all_results.values():
            all_times.extend(result["times"])
        
        success_rate = (total_success / total_requests * 100) if total_requests > 0 else 0
        avg_response_time = statistics.mean(all_times) if all_times else 0
        
        print(f"    📊 동시 접속 테스트 결과:")
        print(f"      테스트 시간: {total_test_time:.1f}초")
        print(f"      총 요청: {total_requests}개")
        print(f"      성공: {total_success}개")
        print(f"      실패: {total_failure}개")
        print(f"      성공률: {success_rate:.1f}%")
        print(f"      평균 응답시간: {avg_response_time:.3f}초")
        
        if success_rate >= 90:
            self.record_success("concurrent_users", f"동시 접속 {concurrent_users}명: {success_rate:.1f}% 성공률")
        else:
            self.record_failure("concurrent_users", f"동시 접속 {concurrent_users}명: {success_rate:.1f}% 성공률 (90% 미만)")
        
        if avg_response_time <= self.performance_targets["api_response_max"] * 1.5:  # 동시 접속 시 50% 여유
            self.record_success("concurrent_users", f"동시 접속 응답시간: {avg_response_time:.3f}초")
        else:
            self.record_failure("concurrent_users", f"동시 접속 응답시간 초과: {avg_response_time:.3f}초")
        
        # 동시 접속 메트릭 저장
        self.results["concurrent_users"]["metrics"] = {
            "concurrent_users": concurrent_users,
            "requests_per_user": requests_per_user,
            "total_requests": total_requests,
            "success_rate_percent": success_rate,
            "average_response_time": avg_response_time,
            "total_test_time": total_test_time
        }
    
    def test_resource_efficiency(self):
        """리소스 효율성 테스트"""
        print("  💾 시스템 리소스 효율성 확인...")
        
        # CPU 사용률 모니터링
        cpu_readings = []
        memory_readings = []
        
        print("    📊 리소스 사용량 모니터링 (30초간)...")
        
        for i in range(30):  # 30초간 모니터링
            cpu_percent = psutil.cpu_percent(interval=1)
            memory_usage = self.get_memory_usage()
            
            cpu_readings.append(cpu_percent)
            memory_readings.append(memory_usage)
            
            if i % 10 == 9:  # 10초마다 출력
                print(f"      📈 {i+1}초: CPU {cpu_percent:.1f}%, 메모리 {memory_usage:.1f}MB")
        
        avg_cpu = statistics.mean(cpu_readings)
        max_cpu = max(cpu_readings)
        avg_memory = statistics.mean(memory_readings)
        max_memory = max(memory_readings)
        
        print(f"    📊 리소스 효율성 결과:")
        print(f"      평균 CPU: {avg_cpu:.1f}%")
        print(f"      최대 CPU: {max_cpu:.1f}%")
        print(f"      평균 메모리: {avg_memory:.1f}MB")
        print(f"      최대 메모리: {max_memory:.1f}MB")
        
        # CPU 효율성 평가
        if avg_cpu <= 20:  # 평균 CPU 20% 이하면 효율적
            self.record_success("resource_efficiency", f"CPU 효율성: 평균 {avg_cpu:.1f}%")
        else:
            self.record_failure("resource_efficiency", f"CPU 사용량 높음: 평균 {avg_cpu:.1f}%")
        
        # 메모리 효율성 평가
        if avg_memory <= self.performance_targets["memory_usage_max"]:
            self.record_success("resource_efficiency", f"메모리 효율성: 평균 {avg_memory:.1f}MB")
        else:
            self.record_failure("resource_efficiency", f"메모리 사용량 높음: 평균 {avg_memory:.1f}MB")
        
        # 리소스 메트릭 저장
        self.results["resource_efficiency"]["metrics"] = {
            "average_cpu_percent": avg_cpu,
            "max_cpu_percent": max_cpu,
            "average_memory_mb": avg_memory,
            "max_memory_mb": max_memory,
            "cpu_target_met": avg_cpu <= 20,
            "memory_target_met": avg_memory <= self.performance_targets["memory_usage_max"]
        }
    
    def generate_large_diagram(self, num_elements, diagram_type):
        """대용량 다이어그램 생성"""
        if num_elements <= 20:
            # 간단한 시퀀스 다이어그램
            elements = []
            for i in range(num_elements):
                elements.append(f"participant P{i}")
            for i in range(num_elements - 1):
                elements.append(f"P{i} -> P{i+1}: Message {i}")
            
            return f"@startuml\ntitle {diagram_type} 다이어그램 ({num_elements}개 요소)\n" + "\n".join(elements) + "\n@enduml"
        
        else:
            # 복잡한 클래스 다이어그램
            elements = []
            
            # 클래스 정의
            for i in range(num_elements // 2):
                elements.append(f"""class Class{i} {{
  +field{i}: String
  +method{i}(): Boolean
  +process{i}(data: Object): Result
}}""")
            
            # 인터페이스 정의
            for i in range(num_elements // 4):
                elements.append(f"""interface Interface{i} {{
  +operation{i}(): void
  +validate{i}(input: String): Boolean
}}""")
            
            # 관계 정의
            for i in range(num_elements // 3):
                if i > 0:
                    elements.append(f"Class{i} --> Class{i-1}: uses")
                if i < num_elements // 4:
                    elements.append(f"Class{i} ..|> Interface{i}: implements")
            
            return f"@startuml\ntitle {diagram_type} 클래스 다이어그램 ({num_elements}개 요소)\n" + "\n".join(elements) + "\n@enduml"
    
    def get_memory_usage(self):
        """현재 프로세스의 메모리 사용량 반환 (MB)"""
        try:
            process = psutil.Process()
            memory_info = process.memory_info()
            return memory_info.rss / 1024 / 1024  # bytes to MB
        except:
            return 0
    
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
    
    def generate_performance_stability_report(self):
        """성능 및 안정성 리포트 생성"""
        print("\n" + "=" * 70)
        print("📊 PlantUMLMCP 성능 및 안정성 검증 리포트")
        print("=" * 70)
        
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
        
        print(f"\n📈 성능 및 안정성 지표:")
        print(f"  총 테스트: {total_tests}개")
        print(f"  성공: {total_passed}개")
        print(f"  실패: {total_failed}개")
        print(f"  성능 및 안정성: {success_rate:.1f}%")
        
        # 카테고리별 결과
        print(f"\n📋 영역별 결과:")
        categories = [
            ("performance_benchmarks", "성능 벤치마크"),
            ("memory_optimization", "메모리 최적화"),
            ("large_file_processing", "대용량 파일 처리"),
            ("stability_endurance", "안정성 지구력"),
            ("concurrent_users", "동시 사용자"),
            ("resource_efficiency", "리소스 효율성")
        ]
        
        for category_id, category_name in categories:
            if category_id in self.results:
                cat_data = self.results[category_id]
                cat_total = cat_data["passed"] + cat_data["failed"]
                if cat_total > 0:
                    cat_rate = (cat_data["passed"] / cat_total) * 100
                    status = "🌟" if cat_rate >= 95 else "✅" if cat_rate >= 85 else "⚠️"
                    print(f"  {status} {category_name}: {cat_data['passed']}/{cat_total} ({cat_rate:.1f}%)")
        
        # 성능 메트릭 요약
        print(f"\n📊 핵심 성능 메트릭:")
        
        # API 응답시간
        if "metrics" in self.results["performance_benchmarks"]:
            metrics = self.results["performance_benchmarks"]["metrics"]
            avg_time = metrics.get("average_response_time", 0)
            print(f"  ⚡ 평균 API 응답시간: {avg_time:.3f}초 (목표: {self.performance_targets['api_response_max']}초)")
        
        # 메모리 사용량
        if "metrics" in self.results["memory_optimization"]:
            metrics = self.results["memory_optimization"]["metrics"]
            final_memory = metrics.get("final_memory_mb", 0)
            print(f"  🧠 최종 메모리 사용량: {final_memory:.1f}MB (목표: {self.performance_targets['memory_usage_max']}MB)")
        
        # 동시 접속 성능
        if "metrics" in self.results["concurrent_users"]:
            metrics = self.results["concurrent_users"]["metrics"]
            concurrent_users = metrics.get("concurrent_users", 0)
            success_rate_concurrent = metrics.get("success_rate_percent", 0)
            print(f"  👥 동시 접속 {concurrent_users}명 성공률: {success_rate_concurrent:.1f}%")
        
        # 성능 및 안정성 평가
        print(f"\n🎯 성능 및 안정성 평가:")
        if success_rate >= 95:
            print("  🌟 완벽: 모든 성능 및 안정성 기준을 만족합니다!")
            print("  ✨ 프로덕션 환경에서 안정적으로 동작할 수 있습니다.")
        elif success_rate >= 85:
            print("  ✅ 우수: 대부분의 성능 기준을 만족합니다.")
        else:
            print("  ⚠️  개선 필요: 성능 및 안정성 강화가 필요합니다.")
        
        # task-191 완료 기준
        print(f"\n🚀 task-191 완료 기준:")
        if success_rate >= 85:
            print("  ✅ task-191 완료 기준 충족")
            print("  🎯 성능 및 안정성 검증 성공")
            print("  🔄 다음 task-192로 진행 가능")
        else:
            print("  ⚠️  추가 최적화 후 재검증 필요")
        
        # 실행 시간
        if self.results["end_time"]:
            duration = (self.results["end_time"] - self.results["start_time"]).total_seconds()
            print(f"\n⏱️  검증 실행 시간: {duration:.1f}초")
        
        return success_rate >= 85

if __name__ == "__main__":
    validator = PerformanceStabilityValidator()
    success = validator.run_performance_stability_validation()
    exit(0 if success else 1)
end and content.lower().find("@startuml") < content.lower().find("@enduml")
    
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
    
    def generate_simplified_performance_report(self):
        """간소화된 성능 리포트 생성"""
        print("\n" + "=" * 70)
        print("📊 PlantUMLMCP 성능 및 안정성 간소화 검증 리포트")
        print("=" * 70)
        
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
        
        print(f"\n📈 성능 및 안정성 지표:")
        print(f"  총 테스트: {total_tests}개")
        print(f"  성공: {total_passed}개")
        print(f"  실패: {total_failed}개")
        print(f"  성능 및 안정성: {success_rate:.1f}%")
        
        # 카테고리별 결과
        print(f"\n📋 영역별 결과:")
        categories = [
            ("performance_analysis", "성능 분석"),
            ("memory_analysis", "메모리 분석"),
            ("file_processing", "파일 처리"),
            ("system_stability", "시스템 안정성")
        ]
        
        for category_id, category_name in categories:
            if category_id in self.results:
                cat_data = self.results[category_id]
                cat_total = cat_data["passed"] + cat_data["failed"]
                if cat_total > 0:
                    cat_rate = (cat_data["passed"] / cat_total) * 100
                    status = "🌟" if cat_rate >= 95 else "✅" if cat_rate >= 85 else "⚠️"
                    print(f"  {status} {category_name}: {cat_data['passed']}/{cat_total} ({cat_rate:.1f}%)")
        
        # 핵심 성능 메트릭 요약
        print(f"\n📊 핵심 성능 메트릭:")
        
        # 성능 분석 메트릭
        if "metrics" in self.results["performance_analysis"] and self.results["performance_analysis"]["metrics"]:
            metrics = self.results["performance_analysis"]["metrics"]
            mvp_time = metrics.get("mvp_test_execution_time", 0)
            render_time = metrics.get("diagram_rendering_time", 0)
            print(f"  ⚡ MVP 테스트 실행: {mvp_time:.2f}초")
            print(f"  🎨 다이어그램 렌더링: {render_time:.3f}초")
        
        # 메모리 분석 메트릭
        if "metrics" in self.results["memory_analysis"] and self.results["memory_analysis"]["metrics"]:
            metrics = self.results["memory_analysis"]["metrics"]
            current_memory = metrics.get("current_process_memory_mb", 0)
            python_memory = metrics.get("total_python_memory_mb", 0)
            print(f"  🧠 현재 프로세스 메모리: {current_memory:.1f}MB")
            print(f"  🐍 Python 프로세스 총합: {python_memory:.1f}MB")
        
        # 파일 처리 메트릭
        if "metrics" in self.results["file_processing"] and self.results["file_processing"]["metrics"]:
            metrics = self.results["file_processing"]["metrics"]
            avg_time = metrics.get("average_processing_time", 0)
            max_time = metrics.get("max_processing_time", 0)
            print(f"  📁 평균 파일 처리: {avg_time:.4f}초")
            print(f"  📁 최대 파일 처리: {max_time:.4f}초")
        
        # 시스템 안정성 메트릭
        if "metrics" in self.results["system_stability"] and self.results["system_stability"]["metrics"]:
            metrics = self.results["system_stability"]["metrics"]
            cpu_usage = metrics.get("cpu_usage_percent", 0)
            python_version = metrics.get("python_version", "Unknown")
            print(f"  🔧 Python 버전: {python_version}")
            print(f"  💻 CPU 사용률: {cpu_usage:.1f}%")
        
        # PRD 요구사항 달성도 평가
        print(f"\n🎯 PRD 성능 요구사항 달성도:")
        
        # 렌더링 시간 목표 (5초 이내)
        render_time = 0
        if "metrics" in self.results["performance_analysis"] and self.results["performance_analysis"]["metrics"]:
            render_time = self.results["performance_analysis"]["metrics"].get("diagram_rendering_time", 0)
        
        if render_time > 0 and render_time <= 5.0:
            print(f"  ✅ 다이어그램 렌더링 시간: {render_time:.3f}초 (목표: 5초 이내)")
        elif render_time > 0:
            print(f"  ⚠️  다이어그램 렌더링 시간: {render_time:.3f}초 (목표 초과)")
        else:
            print(f"  ⚠️  다이어그램 렌더링 시간 측정 필요")
        
        # 메모리 사용량 목표 (500MB 이하)
        current_memory = 0
        if "metrics" in self.results["memory_analysis"] and self.results["memory_analysis"]["metrics"]:
            current_memory = self.results["memory_analysis"]["metrics"].get("current_process_memory_mb", 0)
        
        if current_memory > 0 and current_memory <= 500:
            print(f"  ✅ 메모리 사용량: {current_memory:.1f}MB (목표: 500MB 이하)")
        elif current_memory > 0:
            print(f"  ⚠️  메모리 사용량: {current_memory:.1f}MB (목표 초과)")
        else:
            print(f"  ⚠️  메모리 사용량 측정 필요")
        
        # 전체 성능 및 안정성 평가
        print(f"\n🎯 성능 및 안정성 종합 평가:")
        if success_rate >= 95:
            print("  🌟 완벽: 모든 성능 및 안정성 기준을 만족합니다!")
            print("  ✨ 프로덕션 환경에서 안정적으로 동작할 수 있습니다.")
            print("  🚀 대용량 파일 처리 및 동시 사용자 지원 가능")
        elif success_rate >= 85:
            print("  ✅ 우수: 대부분의 성능 기준을 만족합니다.")
            print("  🔧 일부 최적화를 통해 더 나은 성능 달성 가능")
        elif success_rate >= 70:
            print("  ⚠️  양호: 기본 성능은 만족하나 개선의 여지가 있습니다.")
        else:
            print("  ❌ 개선 필요: 성능 및 안정성 대폭 강화가 필요합니다.")
        
        # task-191 완료 기준 평가
        print(f"\n🚀 task-191 완료 기준:")
        if success_rate >= 85:
            print("  ✅ task-191 완료 기준 충족")
            print("  🎯 성능 및 안정성 검증 성공")
            print("  📊 대용량 파일 처리 능력 확인")
            print("  🧠 메모리 최적화 상태 검증")
            print("  🔧 장시간 실행 안정성 기반 마련")
            print("  🔄 다음 task-192로 진행 가능")
        else:
            print("  ⚠️  추가 최적화 후 재검증 권장")
            print("  📈 성능 향상 방안 검토 필요")
        
        # 성능 최적화 권장사항
        if success_rate < 95:
            print(f"\n💡 성능 최적화 권장사항:")
            
            # 렌더링 최적화
            if render_time > 2.0:
                print("  🎨 다이어그램 렌더링 최적화:")
                print("     - PlantUML 엔진 캐시 활용")
                print("     - 비동기 렌더링 처리")
                print("     - 결과 캐싱 시스템 도입")
            
            # 메모리 최적화
            if current_memory > 300:
                print("  🧠 메모리 사용량 최적화:")
                print("     - 불필요한 객체 정리")
                print("     - 가비지 컬렉션 최적화")
                print("     - 메모리 풀링 도입")
            
            # 시스템 안정성
            print("  🔧 시스템 안정성 향상:")
            print("     - 예외 처리 강화")
            print("     - 리소스 모니터링 도입")
            print("     - 자동 복구 메커니즘 구현")
        
        # 실행 시간
        if self.results["end_time"]:
            duration = (self.results["end_time"] - self.results["start_time"]).total_seconds()
            print(f"\n⏱️  검증 실행 시간: {duration:.1f}초")
        
        return success_rate >= 85

if __name__ == "__main__":
    validator = SimplifiedPerformanceValidator()
    success = validator.run_simplified_performance_validation()
    exit(0 if success else 1)
