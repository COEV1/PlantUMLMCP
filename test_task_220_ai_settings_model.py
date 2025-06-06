#!/usr/bin/env python3
"""
Task-220: AI 설정 데이터 모델 설계 테스트
"""

import os
import sys
import tempfile
import shutil
from datetime import datetime

# 프로젝트 루트 경로 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models import (
    AIProvider,
    AIModel,
    ConnectionMode,
    AISettingsModel,
    AISettingsCreate,
    AISettingsUpdate,
    AISettingsResponse,
    EncryptionManager,
    AISettingsStorage,
    get_default_settings,
    get_model_list_by_provider,
    validate_api_key_format
)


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


def test_ai_settings_model(result: TestResult):
    """AI 설정 모델 기본 테스트"""
    try:
        # 기본 생성 테스트
        settings = AISettingsModel()
        result.add_test("AI 설정 모델 기본 생성", True)
        
        # 기본값 검증
        assert settings.provider == AIProvider.CLAUDE_DESKTOP
        assert settings.model == AIModel.CLAUDE_DESKTOP_DEFAULT
        assert settings.connection_mode == ConnectionMode.AUTO
        result.add_test("AI 설정 모델 기본값 검증", True)
        
        # 사용자 정의 설정 생성
        custom_settings = AISettingsModel(
            provider=AIProvider.ANTHROPIC,
            model=AIModel.CLAUDE_3_5_SONNET,
            timeout=60,
            temperature=0.5
        )
        assert custom_settings.provider == AIProvider.ANTHROPIC
        assert custom_settings.timeout == 60
        result.add_test("AI 설정 모델 사용자 정의 생성", True)
        
    except Exception as e:
        result.add_test("AI 설정 모델 테스트", False, str(e))


def test_encryption_manager(result: TestResult):
    """암호화 관리자 테스트"""
    try:
        # 임시 디렉토리 사용
        with tempfile.TemporaryDirectory() as temp_dir:
            # 원래 홈 디렉토리 백업
            original_home = os.path.expanduser("~")
            
            # 임시 홈 디렉토리 설정
            os.environ["HOME"] = temp_dir
            
            encryption_manager = EncryptionManager()
            
            # 암호화/복호화 테스트
            test_text = "sk-ant-test-api-key-12345"
            encrypted = encryption_manager.encrypt(test_text)
            decrypted = encryption_manager.decrypt(encrypted)
            
            assert decrypted == test_text
            assert encrypted != test_text
            result.add_test("암호화/복호화 기능", True)
            
            # 빈 문자열 처리 테스트
            empty_encrypted = encryption_manager.encrypt("")
            empty_decrypted = encryption_manager.decrypt(empty_encrypted)
            assert empty_decrypted == ""
            result.add_test("빈 문자열 암호화 처리", True)
            
            # 홈 디렉토리 복원
            os.environ["HOME"] = original_home
            
    except Exception as e:
        result.add_test("암호화 관리자 테스트", False, str(e))


def test_utility_functions(result: TestResult):
    """유틸리티 함수 테스트"""
    try:
        # 기본 설정 생성 테스트
        default_settings = get_default_settings()
        assert isinstance(default_settings, AISettingsModel)
        result.add_test("기본 설정 생성", True)
        
        # 제공업체별 모델 목록 테스트
        anthropic_models = get_model_list_by_provider(AIProvider.ANTHROPIC)
        assert AIModel.CLAUDE_3_5_SONNET in anthropic_models
        assert len(anthropic_models) >= 3
        result.add_test("Anthropic 모델 목록", True)
        
        openai_models = get_model_list_by_provider(AIProvider.OPENAI)
        assert AIModel.GPT_4 in openai_models
        result.add_test("OpenAI 모델 목록", True)
        
        # API 키 형식 검증 테스트
        valid_anthropic_key = "sk-ant-api03-test-key-12345"
        assert validate_api_key_format(AIProvider.ANTHROPIC, valid_anthropic_key) == True
        result.add_test("유효한 Anthropic API 키 검증", True)
        
        invalid_anthropic_key = "invalid-key"
        assert validate_api_key_format(AIProvider.ANTHROPIC, invalid_anthropic_key) == False
        result.add_test("무효한 Anthropic API 키 검증", True)
        
        # Claude Desktop은 API 키 없어도 유효
        assert validate_api_key_format(AIProvider.CLAUDE_DESKTOP, "") == True
        result.add_test("Claude Desktop 빈 API 키 검증", True)
        
    except Exception as e:
        result.add_test("유틸리티 함수 테스트", False, str(e))


def main():
    """메인 테스트 실행"""
    print("🚀 Task-220: AI 설정 데이터 모델 설계 테스트 시작")
    print("="*60)
    
    result = TestResult()
    
    # 각 테스트 실행
    test_ai_settings_model(result)
    test_encryption_manager(result)
    test_utility_functions(result)
    
    # 결과 요약
    success = result.summary()
    
    if success:
        print(f"\n🎉 모든 테스트가 성공적으로 완료되었습니다!")
        print(f"✅ AI 설정 데이터 모델이 올바르게 설계되었습니다.")
        return 0
    else:
        print(f"\n❌ 일부 테스트가 실패했습니다. 코드를 확인해주세요.")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
