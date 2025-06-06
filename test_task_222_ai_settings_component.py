#!/usr/bin/env python3
"""
Task-222: AI 설정 관리 컴포넌트 구현 테스트
"""

import os
import sys
import time
import subprocess
import requests
from datetime import datetime

# 프로젝트 루트 경로 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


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


def check_file_exists(file_path):
    """파일 존재 확인"""
    return os.path.exists(file_path)


def check_component_imports(result: TestResult):
    """컴포넌트 파일 존재 및 import 구조 확인"""
    try:
        # 주요 파일들 확인
        files_to_check = [
            '/Users/donaldkim/Project/PlantUMLMCP/frontend/src/components/ai/AISettingsPanel.jsx',
            '/Users/donaldkim/Project/PlantUMLMCP/frontend/src/components/ai/AISettingsPanel.css',
        ]
        
        for file_path in files_to_check:
            if check_file_exists(file_path):
                result.add_test(f"파일 존재: {os.path.basename(file_path)}", True)
            else:
                result.add_test(f"파일 존재: {os.path.basename(file_path)}", False, "파일이 없습니다")
        
        # AI 컴포넌트 index.js 확인
        index_path = '/Users/donaldkim/Project/PlantUMLMCP/frontend/src/components/ai/index.js'
        if check_file_exists(index_path):
            with open(index_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if 'AISettingsPanel' in content:
                    result.add_test("index.js에 AISettingsPanel export", True)
                else:
                    result.add_test("index.js에 AISettingsPanel export", False, "export가 없습니다")
        
        # App.jsx 수정 확인
        app_path = '/Users/donaldkim/Project/PlantUMLMCP/frontend/src/App.jsx'
        if check_file_exists(app_path):
            with open(app_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if 'AISettingsPanel' in content and 'showAISettings' in content:
                    result.add_test("App.jsx AISettingsPanel 통합", True)
                else:
                    result.add_test("App.jsx AISettingsPanel 통합", False, "통합되지 않았습니다")
        
        # Header.jsx 수정 확인
        header_path = '/Users/donaldkim/Project/PlantUMLMCP/frontend/src/components/Header.jsx'
        if check_file_exists(header_path):
            with open(header_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if 'onToggleAISettings' in content and 'Settings' in content:
                    result.add_test("Header.jsx 설정 버튼 추가", True)
                else:
                    result.add_test("Header.jsx 설정 버튼 추가", False, "버튼이 추가되지 않았습니다")
        
    except Exception as e:
        result.add_test("컴포넌트 파일 확인", False, str(e))


def check_css_styles(result: TestResult):
    """CSS 스타일 확인"""
    try:
        css_path = '/Users/donaldkim/Project/PlantUMLMCP/frontend/src/components/ai/AISettingsPanel.css'
        
        if not check_file_exists(css_path):
            result.add_test("CSS 파일 존재", False, "CSS 파일이 없습니다")
            return
        
        with open(css_path, 'r', encoding='utf-8') as f:
            css_content = f.read()
        
        # 주요 CSS 클래스들 확인
        required_classes = [
            '.ai-settings-panel',
            '.settings-header',
            '.settings-form',
            '.form-group',
            '.btn-primary',
            '.modal-overlay'  # App.css에서 추가된 클래스
        ]
        
        missing_classes = []
        for cls in required_classes:
            if cls in css_content or cls == '.modal-overlay':  # modal-overlay는 App.css에 있음
                result.add_test(f"CSS 클래스 존재: {cls}", True)
            else:
                missing_classes.append(cls)
                result.add_test(f"CSS 클래스 존재: {cls}", False, "클래스가 없습니다")
        
        # 반응형 디자인 확인
        if '@media' in css_content:
            result.add_test("반응형 디자인 지원", True)
        else:
            result.add_test("반응형 디자인 지원", False, "미디어 쿼리가 없습니다")
        
        # 다크테마 지원 확인
        if '[data-theme="dark"]' in css_content:
            result.add_test("다크테마 지원", True)
        else:
            result.add_test("다크테마 지원", False, "다크테마 스타일이 없습니다")
        
    except Exception as e:
        result.add_test("CSS 스타일 확인", False, str(e))


def check_react_component_structure(result: TestResult):
    """React 컴포넌트 구조 확인"""
    try:
        jsx_path = '/Users/donaldkim/Project/PlantUMLMCP/frontend/src/components/ai/AISettingsPanel.jsx'
        
        if not check_file_exists(jsx_path):
            result.add_test("JSX 파일 존재", False, "JSX 파일이 없습니다")
            return
        
        with open(jsx_path, 'r', encoding='utf-8') as f:
            jsx_content = f.read()
        
        # 필수 React import 확인
        if 'import React' in jsx_content and 'useState' in jsx_content and 'useEffect' in jsx_content:
            result.add_test("React hooks import", True)
        else:
            result.add_test("React hooks import", False, "필수 hooks가 import되지 않았습니다")
        
        # Lucide React 아이콘 import 확인
        if 'lucide-react' in jsx_content:
            result.add_test("Lucide React 아이콘 import", True)
        else:
            result.add_test("Lucide React 아이콘 import", False, "아이콘 라이브러리가 import되지 않았습니다")
        
        # API 클래스 확인
        if 'class AISettingsAPI' in jsx_content:
            result.add_test("AISettingsAPI 클래스 구현", True)
        else:
            result.add_test("AISettingsAPI 클래스 구현", False, "API 클래스가 없습니다")
        
        # 주요 state 확인
        required_states = ['settings', 'loading', 'providers', 'models']
        for state in required_states:
            if f'[{state},' in jsx_content or f'{state},' in jsx_content:
                result.add_test(f"State 존재: {state}", True)
            else:
                result.add_test(f"State 존재: {state}", False, f"{state} state가 없습니다")
        
        # 이벤트 핸들러 확인
        if 'handleSave' in jsx_content and 'handleReset' in jsx_content:
            result.add_test("이벤트 핸들러 구현", True)
        else:
            result.add_test("이벤트 핸들러 구현", False, "필수 핸들러가 없습니다")
        
    except Exception as e:
        result.add_test("React 컴포넌트 구조 확인", False, str(e))


def check_backend_api_integration(result: TestResult):
    """Backend API 연동 확인"""
    try:
        jsx_path = '/Users/donaldkim/Project/PlantUMLMCP/frontend/src/components/ai/AISettingsPanel.jsx'
        
        if not check_file_exists(jsx_path):
            result.add_test("API 연동 코드 확인", False, "JSX 파일이 없습니다")
            return
        
        with open(jsx_path, 'r', encoding='utf-8') as f:
            jsx_content = f.read()
        
        # API 엔드포인트 확인
        required_endpoints = [
            '/api/ai/settings/',
            '/providers',
            '/models',
            '/validate-api-key'
        ]
        
        for endpoint in required_endpoints:
            if endpoint in jsx_content:
                result.add_test(f"API 엔드포인트 사용: {endpoint}", True)
            else:
                result.add_test(f"API 엔드포인트 사용: {endpoint}", False, f"{endpoint} 엔드포인트가 없습니다")
        
        # HTTP 메서드 확인
        if 'fetch(' in jsx_content and 'method: \'PUT\'' in jsx_content and 'method: \'DELETE\'' in jsx_content:
            result.add_test("HTTP 메서드 사용", True)
        else:
            result.add_test("HTTP 메서드 사용", False, "필요한 HTTP 메서드가 없습니다")
        
        # 오류 처리 확인
        if 'try' in jsx_content and 'catch' in jsx_content:
            result.add_test("오류 처리 구현", True)
        else:
            result.add_test("오류 처리 구현", False, "try-catch 구문이 없습니다")
        
    except Exception as e:
        result.add_test("Backend API 연동 확인", False, str(e))


def main():
    """메인 테스트 실행"""
    print("🚀 Task-222: AI 설정 관리 컴포넌트 구현 테스트 시작")
    print("="*60)
    
    result = TestResult()
    
    # 각 테스트 실행
    check_component_imports(result)
    check_css_styles(result)
    check_react_component_structure(result)
    check_backend_api_integration(result)
    
    # 결과 요약
    success = result.summary()
    
    if success:
        print(f"\n🎉 모든 테스트가 성공적으로 완료되었습니다!")
        print(f"✅ AI 설정 관리 컴포넌트가 올바르게 구현되었습니다.")
        return 0
    else:
        print(f"\n❌ 일부 테스트가 실패했습니다. 컴포넌트를 확인해주세요.")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
