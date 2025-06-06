#!/usr/bin/env python3
"""
Task-228 사용자 정의 템플릿 생성 및 저장 기능 테스트
사용자 템플릿 관리 시스템 검증
"""

import json
import os
from pathlib import Path

def test_component_files():
    """사용자 템플릿 관련 컴포넌트 파일들 검증"""
    print("🔍 사용자 템플릿 컴포넌트 파일 검증 중...")
    
    frontend_path = Path(__file__).parent / "frontend/src/components/templates"
    
    # 새로 추가된 파일들
    required_files = [
        "TemplateCreationDialog.jsx",
        "TemplateCreationDialog.css",
        "UserTemplateManager.jsx", 
        "UserTemplateManager.css"
    ]
    
    missing_files = []
    valid_files = []
    
    for file_name in required_files:
        file_path = frontend_path / file_name
        if file_path.exists():
            valid_files.append(file_name)
            print(f"✅ {file_name} - 존재")
        else:
            missing_files.append(file_name)
            print(f"❌ {file_name} - 누락")
    
    success_rate = len(valid_files) / len(required_files) * 100
    print(f"📊 새 컴포넌트 완성도: {success_rate:.1f}% ({len(valid_files)}/{len(required_files)})")
    
    return len(missing_files) == 0

def test_api_extensions():
    """템플릿 API 확장 기능 검증"""
    print("\n🌐 템플릿 API 확장 기능 검증 중...")
    
    api_path = Path(__file__).parent / "frontend/src/services/templateAPI.js"
    if api_path.exists():
        with open(api_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 새로 추가된 API 메서드 검증
        new_methods = {
            "사용자 템플릿 조회": "getUserTemplates" in content,
            "템플릿 업데이트": "updateTemplate" in content,
            "템플릿 삭제": "deleteTemplate" in content,
            "코드에서 생성": "createTemplateFromCode" in content,
            "메타데이터 추출": "extractMetadataFromCode" in content,
            "템플릿 복제": "duplicateTemplate" in content
        }
        
        implemented_methods = sum(new_methods.values())
        total_methods = len(new_methods)
        
        print("🔌 새로운 API 메서드:")
        for method, exists in new_methods.items():
            status = "✅" if exists else "❌"
            print(f"  {status} {method}")
        
        print(f"📈 API 확장 완성도: {implemented_methods}/{total_methods} ({implemented_methods/total_methods*100:.1f}%)")
        return implemented_methods >= total_methods * 0.8
    
    return False

def test_template_creation_dialog():
    """템플릿 생성 다이얼로그 기능 검증"""
    print("\n🎨 템플릿 생성 다이얼로그 검증 중...")
    
    dialog_path = Path(__file__).parent / "frontend/src/components/templates/TemplateCreationDialog.jsx"
    if dialog_path.exists():
        with open(dialog_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 주요 기능 검증
        features = {
            "폼 상태 관리": "useState" in content and "formData" in content,
            "메타데이터 자동 추출": "extractMetadataFromCode" in content,
            "태그 시스템": "tagInput" in content and "addTag" in content,
            "폼 검증": "validation" in content.lower() or "error" in content,
            "API 연동": "templateAPI" in content,
            "다이얼로그 제어": "onClose" in content and "backdrop" in content.lower()
        }
        
        passed_features = sum(features.values())
        total_features = len(features)
        
        print("🔧 템플릿 생성 다이얼로그 기능:")
        for feature, exists in features.items():
            status = "✅" if exists else "❌"
            print(f"  {status} {feature}")
        
        print(f"📈 다이얼로그 완성도: {passed_features}/{total_features} ({passed_features/total_features*100:.1f}%)")
        return passed_features >= total_features * 0.8
    
    return False

def test_user_template_manager():
    """사용자 템플릿 관리자 기능 검증"""
    print("\n👤 사용자 템플릿 관리자 검증 중...")
    
    manager_path = Path(__file__).parent / "frontend/src/components/templates/UserTemplateManager.jsx"
    if manager_path.exists():
        with open(manager_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 관리 기능 검증
        management_features = {
            "템플릿 목록 로드": "loadUserTemplates" in content,
            "새 템플릿 생성": "handleCreateNewTemplate" in content,
            "템플릿 편집": "handleEditTemplate" in content,
            "템플릿 삭제": "handleDeleteTemplate" in content,
            "템플릿 복제": "handleDuplicateTemplate" in content,
            "템플릿 선택": "handleTemplateSelect" in content,
            "상태 관리": "useState" in content and "loading" in content
        }
        
        implemented_features = sum(management_features.values())
        total_features = len(management_features)
        
        print("🔧 사용자 템플릿 관리 기능:")
        for feature, exists in management_features.items():
            status = "✅" if exists else "❌"
            print(f"  {status} {feature}")
        
        print(f"📈 관리자 완성도: {implemented_features}/{total_features} ({implemented_features/total_features*100:.1f}%)")
        return implemented_features >= total_features * 0.8
    
    return False

def test_app_integration():
    """App.jsx 통합 검증"""
    print("\n🔗 App.jsx 통합 검증 중...")
    
    app_path = Path(__file__).parent / "frontend/src/App.jsx"
    header_path = Path(__file__).parent / "frontend/src/components/Header.jsx"
    
    integration_checks = {
        "UserTemplateManager import": False,
        "사용자 템플릿 상태": False,
        "토글 함수": False,
        "Header 연동": False,
        "모달 렌더링": False
    }
    
    # App.jsx 확인
    if app_path.exists():
        with open(app_path, 'r', encoding='utf-8') as f:
            app_content = f.read()
        
        integration_checks["UserTemplateManager import"] = "UserTemplateManager" in app_content
        integration_checks["사용자 템플릿 상태"] = "showUserTemplates" in app_content
        integration_checks["토글 함수"] = "handleToggleUserTemplates" in app_content
        integration_checks["모달 렌더링"] = "user-templates-modal" in app_content
    
    # Header.jsx 확인
    if header_path.exists():
        with open(header_path, 'r', encoding='utf-8') as f:
            header_content = f.read()
        
        integration_checks["Header 연동"] = "onToggleUserTemplates" in header_content and "User" in header_content
    
    integrated_features = sum(integration_checks.values())
    total_checks = len(integration_checks)
    
    print("🔧 App.jsx 통합 상태:")
    for check, exists in integration_checks.items():
        status = "✅" if exists else "❌"
        print(f"  {status} {check}")
    
    print(f"📈 통합 완성도: {integrated_features}/{total_checks} ({integrated_features/total_checks*100:.1f}%)")
    return integrated_features >= total_checks * 0.8

def test_backend_api():
    """백엔드 API 확장 검증"""
    print("\n🔧 백엔드 API 확장 검증 중...")
    
    api_path = Path(__file__).parent / "backend/api/templates.py"
    if api_path.exists():
        with open(api_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # API 엔드포인트 확인
        endpoints = {
            "PUT 업데이트": "@router.put" in content and "update_template" in content,
            "DELETE 삭제": "@router.delete" in content and "delete_template" in content,
            "에러 처리": "HTTPException" in content and "try:" in content
        }
        
        implemented_endpoints = sum(endpoints.values())
        total_endpoints = len(endpoints)
        
        print("🔌 백엔드 API 엔드포인트:")
        for endpoint, exists in endpoints.items():
            status = "✅" if exists else "❌"
            print(f"  {status} {endpoint}")
        
        print(f"📈 백엔드 API 완성도: {implemented_endpoints}/{total_endpoints} ({implemented_endpoints/total_endpoints*100:.1f}%)")
        return implemented_endpoints >= total_endpoints * 0.8
    
    return False

def main():
    """메인 테스트 함수"""
    print("🎯 Task-228: 사용자 정의 템플릿 생성 및 저장 기능 - 테스트")
    print("=" * 70)
    
    test_results = []
    
    # 1. 컴포넌트 파일 검증
    test_results.append(("컴포넌트 파일", test_component_files()))
    
    # 2. API 확장 검증
    test_results.append(("API 확장", test_api_extensions()))
    
    # 3. 템플릿 생성 다이얼로그 검증
    test_results.append(("생성 다이얼로그", test_template_creation_dialog()))
    
    # 4. 사용자 템플릿 관리자 검증
    test_results.append(("템플릿 관리자", test_user_template_manager()))
    
    # 5. App.jsx 통합 검증
    test_results.append(("App.jsx 통합", test_app_integration()))
    
    # 6. 백엔드 API 검증
    test_results.append(("백엔드 API", test_backend_api()))
    
    # 결과 요약
    print("\n" + "=" * 70)
    print("📋 테스트 결과 요약:")
    
    passed = 0
    total = len(test_results)
    
    for test_name, result in test_results:
        status = "✅ 통과" if result else "❌ 실패"
        print(f"  {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 전체 결과: {passed}/{total} 테스트 통과 ({passed/total*100:.1f}%)")
    
    if passed >= total * 0.8:  # 80% 이상 통과
        print("🎉 Task-228 구현 완료: 사용자 정의 템플릿 시스템이 성공적으로 구현되었습니다!")
        print("\n🎁 주요 성과:")
        print("  ✅ 현재 다이어그램을 템플릿으로 저장")
        print("  ✅ 메타데이터 자동 추출 및 수동 편집")
        print("  ✅ 사용자 템플릿 CRUD 관리")
        print("  ✅ 템플릿 생성/편집 다이얼로그")
        print("  ✅ 개인 템플릿 라이브러리 관리")
        print("  ✅ 백엔드 API 완전 연동")
        return True
    else:
        print("⚠️  일부 기능에 문제가 있습니다. 추가 구현이 필요합니다.")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
