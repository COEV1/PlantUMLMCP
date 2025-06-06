#!/usr/bin/env python3
"""
Task-221: Backend AI 설정 API 구현 테스트
"""

import os
import sys
import tempfile
import requests
import json
import time
from datetime import datetime

# 프로젝트 루트 경로 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models import AIProvider, AIModel, ConnectionMode


class TestResult:
    def __init__(self):
        self.total_tests = 0
        self.passed_tests = 0
        self.failed_tests = []
    
    def add_test(self, test_name: str, passed: bool, error_msg: str = ""):
        self.total_tests += 1
        if passed:
            self.passed_tests += 1
            print(f"✅ {test_name}: PASSED")
        else:
            self.failed_tests.append((test_name, error_msg))
            print(f"❌ {test_name}: FAILED - {error_msg}")
    
    def summary(self):
        print(f"\n{'='*60}")
        print(f"테스트 결과 요약:")
        print(f"총 테스트: {self.total_tests}")
        print(f"성공: {self.passed_tests}")
        print(f"실패: {len(self.failed_tests)}")
        print(f"성공률: {(self.passed_tests/self.total_tests)*100:.1f}%" if self.total_tests > 0 else "0%")
        
        if self.failed_tests:
            print(f"\n실패한 테스트:")
            for test_name, error_msg in self.failed_tests:
                print(f"  - {test_name}: {error_msg}")
        
        return len(self.failed_tests) == 0


# API 베이스 URL
BASE_URL = "http://127.0.0.1:8000"
API_URL = f"{BASE_URL}/api/ai/settings"


def check_server_running():
    """서버가 실행 중인지 확인"""
    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        return response.status_code == 200
    except:
        return False


def test_get_ai_settings(result: TestResult):
    """AI 설정 조회 테스트"""
    try:
        response = requests.get(f"{API_URL}/", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            # 필수 필드 검증
            required_fields = [
                'provider', 'model', 'has_api_key', 'connection_mode',
                'timeout', 'max_retries', 'temperature', 'max_tokens'
            ]
            
            for field in required_fields:
                if field not in data:
                    raise ValueError(f"응답에 필수 필드 '{field}'가 없습니다.")
            
            result.add_test("AI 설정 조회", True)
        else:
            result.add_test("AI 설정 조회", False, f"HTTP {response.status_code}")
        
    except Exception as e:
        result.add_test("AI 설정 조회", False, str(e))


def test_create_ai_settings(result: TestResult):
    """AI 설정 생성 테스트"""
    try:
        # 테스트용 설정 데이터
        settings_data = {
            "provider": "claude_desktop",
            "model": "claude-desktop",
            "connection_mode": "auto",
            "timeout": 45,
            "max_retries": 2,
            "temperature": 0.8,
            "max_tokens": 3000,
            "mcp_enabled": True
        }
        
        response = requests.post(
            f"{API_URL}/",
            json=settings_data,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            # 생성된 설정 검증
            assert data['provider'] == settings_data['provider']
            assert data['timeout'] == settings_data['timeout']
            assert data['temperature'] == settings_data['temperature']
            result.add_test("AI 설정 생성", True)
        else:
            result.add_test("AI 설정 생성", False, f"HTTP {response.status_code}: {response.text}")
        
    except Exception as e:
        result.add_test("AI 설정 생성", False, str(e))


def test_update_ai_settings(result: TestResult):
    """AI 설정 업데이트 테스트"""
    try:
        # 부분 업데이트 데이터
        update_data = {
            "timeout": 60,
            "temperature": 0.9,
            "max_retries": 5
        }
        
        response = requests.put(
            f"{API_URL}/",
            json=update_data,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            # 업데이트된 값 검증
            assert data['timeout'] == update_data['timeout']
            assert data['temperature'] == update_data['temperature']
            assert data['max_retries'] == update_data['max_retries']
            result.add_test("AI 설정 업데이트", True)
        else:
            result.add_test("AI 설정 업데이트", False, f"HTTP {response.status_code}: {response.text}")
        
    except Exception as e:
        result.add_test("AI 설정 업데이트", False, str(e))


def test_get_providers(result: TestResult):
    """AI 제공업체 목록 조회 테스트"""
    try:
        response = requests.get(f"{API_URL}/providers", timeout=10)
        
        if response.status_code == 200:
            providers = response.json()
            # 기본 제공업체들이 포함되어 있는지 확인
            expected_providers = ["anthropic", "openai", "claude_desktop", "local_model"]
            for provider in expected_providers:
                if provider not in providers:
                    raise ValueError(f"제공업체 '{provider}'가 목록에 없습니다.")
            
            result.add_test("AI 제공업체 목록 조회", True)
        else:
            result.add_test("AI 제공업체 목록 조회", False, f"HTTP {response.status_code}")
        
    except Exception as e:
        result.add_test("AI 제공업체 목록 조회", False, str(e))


def test_get_models_by_provider(result: TestResult):
    """제공업체별 모델 목록 조회 테스트"""
    try:
        # Anthropic 모델 조회
        response = requests.get(f"{API_URL}/providers/anthropic/models", timeout=10)
        
        if response.status_code == 200:
            models = response.json()
            # Claude 모델이 포함되어 있는지 확인
            if any("claude" in model.lower() for model in models):
                result.add_test("Anthropic 모델 목록 조회", True)
            else:
                result.add_test("Anthropic 모델 목록 조회", False, "Claude 모델이 없습니다.")
        else:
            result.add_test("Anthropic 모델 목록 조회", False, f"HTTP {response.status_code}")
        
        # OpenAI 모델 조회
        response = requests.get(f"{API_URL}/providers/openai/models", timeout=10)
        
        if response.status_code == 200:
            models = response.json()
            # GPT 모델이 포함되어 있는지 확인
            if any("gpt" in model.lower() for model in models):
                result.add_test("OpenAI 모델 목록 조회", True)
            else:
                result.add_test("OpenAI 모델 목록 조회", False, "GPT 모델이 없습니다.")
        else:
            result.add_test("OpenAI 모델 목록 조회", False, f"HTTP {response.status_code}")
        
    except Exception as e:
        result.add_test("모델 목록 조회", False, str(e))


def test_validate_api_key(result: TestResult):
    """API 키 검증 테스트"""
    try:
        # 유효한 Anthropic API 키 형식 테스트
        response = requests.post(
            f"{API_URL}/validate-api-key",
            params={"provider": "anthropic", "api_key": "sk-ant-api03-test-key"},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('valid') == True:
                result.add_test("유효한 API 키 검증", True)
            else:
                result.add_test("유효한 API 키 검증", False, "유효한 키가 무효하다고 판정됨")
        else:
            result.add_test("유효한 API 키 검증", False, f"HTTP {response.status_code}")
        
        # 무효한 API 키 형식 테스트
        response = requests.post(
            f"{API_URL}/validate-api-key",
            params={"provider": "anthropic", "api_key": "invalid-key"},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('valid') == False:
                result.add_test("무효한 API 키 검증", True)
            else:
                result.add_test("무효한 API 키 검증", False, "무효한 키가 유효하다고 판정됨")
        else:
            result.add_test("무효한 API 키 검증", False, f"HTTP {response.status_code}")
        
    except Exception as e:
        result.add_test("API 키 검증", False, str(e))


def test_reset_settings(result: TestResult):
    """AI 설정 초기화 테스트"""
    try:
        response = requests.delete(f"{API_URL}/", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success') == True:
                result.add_test("AI 설정 초기화", True)
            else:
                result.add_test("AI 설정 초기화", False, "초기화 실패")
        else:
            result.add_test("AI 설정 초기화", False, f"HTTP {response.status_code}")
        
    except Exception as e:
        result.add_test("AI 설정 초기화", False, str(e))


def main():
    """메인 테스트 실행"""
    print("🚀 Task-221: Backend AI 설정 API 구현 테스트 시작")
    print("="*60)
    
    # 서버 실행 확인
    if not check_server_running():
        print("❌ 서버가 실행되지 않았습니다. 먼저 백엔드 서버를 시작해주세요.")
        print("   명령어: cd backend && python main.py")
        return 1
    
    print("✅ 서버 연결 확인 완료")
    
    result = TestResult()
    
    # 각 테스트 실행
    test_get_ai_settings(result)
    test_create_ai_settings(result)
    test_update_ai_settings(result)
    test_get_providers(result)
    test_get_models_by_provider(result)
    test_validate_api_key(result)
    test_reset_settings(result)
    
    # 결과 요약
    success = result.summary()
    
    if success:
        print(f"\n🎉 모든 테스트가 성공적으로 완료되었습니다!")
        print(f"✅ AI 설정 API가 올바르게 구현되었습니다.")
        return 0
    else:
        print(f"\n❌ 일부 테스트가 실패했습니다. API를 확인해주세요.")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
