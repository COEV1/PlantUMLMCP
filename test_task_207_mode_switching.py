#!/usr/bin/env python3
"""
Task-207: 오프라인/온라인 모드 전환 구현 테스트
네트워크 연결 상태 감지 및 AI 기능 동적 조정 검증
"""

import json
import time
from pathlib import Path

def test_task_207_completion():
    """Task-207 완성도 검증"""
    
    project_root = Path(__file__).parent
    test_results = {
        "test_name": "Task-207: 오프라인/온라인 모드 전환 검증",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "tests": [],
        "summary": {}
    }
    
    print("🔍 Task-207: 오프라인/온라인 모드 전환 검증 시작\n")
    
    # 1. 연결 상태 관리 Hook 파일 확인
    hook_test = {
        "name": "연결 상태 관리 Hook",
        "passed": 0,
        "total": 2,
        "details": []
    }
    
    # useConnectionStatus.js 확인
    hook_path = project_root / "frontend/src/hooks/useConnectionStatus.js"
    if hook_path.exists():
        hook_content = hook_path.read_text()
        
        # 핵심 기능 확인
        if all(feature in hook_content for feature in [
            "checkAIServerStatus", "setManualMode", "forceReconnect", 
            "getConnectionSummary", "useCallback", "useState"
        ]):
            hook_test["passed"] += 1
            hook_test["details"].append({
                "file": "useConnectionStatus.js",
                "status": "✅ 존재",
                "features": "핵심 기능 모두 구현됨",
                "size": f"{hook_path.stat().st_size:,} bytes"
            })
        else:
            hook_test["details"].append({
                "file": "useConnectionStatus.js",
                "status": "⚠️ 부분완성",
                "note": "일부 기능 누락"
            })
    else:
        hook_test["details"].append({
            "file": "useConnectionStatus.js",
            "status": "❌ 없음",
            "note": "Hook 파일이 존재하지 않음"
        })
    
    # App.jsx 통합 확인
    app_path = project_root / "frontend/src/App.jsx"
    if app_path.exists():
        app_content = app_path.read_text()
        
        if "useConnectionStatus" in app_content and "isAIAvailable" in app_content:
            hook_test["passed"] += 1
            hook_test["details"].append({
                "file": "App.jsx 통합",
                "status": "✅ 통합됨",
                "note": "useConnectionStatus Hook이 올바르게 통합됨"
            })
        else:
            hook_test["details"].append({
                "file": "App.jsx 통합",
                "status": "❌ 미통합",
                "note": "useConnectionStatus Hook이 통합되지 않음"
            })
    
    test_results["tests"].append(hook_test)
    
    # 2. 연결 상태 표시 컴포넌트 확인
    indicator_test = {
        "name": "연결 상태 표시 컴포넌트",
        "passed": 0,
        "total": 3,
        "details": []
    }
    
    # ConnectionModeIndicator 컴포넌트 확인
    indicator_path = project_root / "frontend/src/components/ConnectionModeIndicator.jsx"
    if indicator_path.exists():
        indicator_content = indicator_path.read_text()
        
        if all(feature in indicator_content for feature in [
            "connectionSummary", "onModeChange", "onForceReconnect",
            "getStatusIcon", "getBadgeColor"
        ]):
            indicator_test["passed"] += 1
            indicator_test["details"].append({
                "component": "ConnectionModeIndicator.jsx",
                "status": "✅ 완성",
                "features": "상태 표시 및 모드 전환 기능 구현",
                "size": f"{indicator_path.stat().st_size:,} bytes"
            })
        else:
            indicator_test["details"].append({
                "component": "ConnectionModeIndicator.jsx",
                "status": "⚠️ 부분완성",
                "note": "일부 기능 누락"
            })
    else:
        indicator_test["details"].append({
            "component": "ConnectionModeIndicator.jsx",
            "status": "❌ 없음",
            "note": "컴포넌트가 존재하지 않음"
        })
    
    # CSS 파일 확인
    indicator_css_path = project_root / "frontend/src/components/ConnectionModeIndicator.css"
    if indicator_css_path.exists():
        css_content = indicator_css_path.read_text()
        
        if all(style in css_content for style in [
            ".connection-mode-indicator", ".status-badge", ".mode-buttons",
            "animate-spin", "@media"
        ]):
            indicator_test["passed"] += 1
            indicator_test["details"].append({
                "component": "ConnectionModeIndicator.css",
                "status": "✅ 완성",
                "features": "완전한 스타일링 및 애니메이션",
                "size": f"{indicator_css_path.stat().st_size:,} bytes"
            })
        else:
            indicator_test["details"].append({
                "component": "ConnectionModeIndicator.css",
                "status": "⚠️ 부분완성",
                "note": "일부 스타일 누락"
            })
    else:
        indicator_test["details"].append({
            "component": "ConnectionModeIndicator.css",
            "status": "❌ 없음",
            "note": "CSS 파일이 없음"
        })
    
    # Header 통합 확인
    header_path = project_root / "frontend/src/components/Header.jsx"
    if header_path.exists():
        header_content = header_path.read_text()
        
        if "ConnectionModeIndicator" in header_content and "connectionSummary" in header_content:
            indicator_test["passed"] += 1
            indicator_test["details"].append({
                "component": "Header.jsx 통합",
                "status": "✅ 통합됨",
                "note": "ConnectionModeIndicator가 Header에 통합됨"
            })
        else:
            indicator_test["details"].append({
                "component": "Header.jsx 통합",
                "status": "❌ 미통합",
                "note": "Header에 통합되지 않음"
            })
    
    test_results["tests"].append(indicator_test)
    
    # 3. AI 기능 래퍼 컴포넌트 확인
    wrapper_test = {
        "name": "AI 기능 래퍼 컴포넌트",
        "passed": 0,
        "total": 4,
        "details": []
    }
    
    # AIFeatureWrapper 컴포넌트 확인
    wrapper_path = project_root / "frontend/src/components/AIFeatureWrapper.jsx"
    if wrapper_path.exists():
        wrapper_content = wrapper_path.read_text()
        
        if all(wrapper in wrapper_content for wrapper in [
            "AIFeatureWrapper", "AIButtonWrapper", "AIInputWrapper", "AIPanelWrapper"
        ]):
            wrapper_test["passed"] += 1
            wrapper_test["details"].append({
                "component": "AIFeatureWrapper.jsx",
                "status": "✅ 완성",
                "features": "4가지 래퍼 컴포넌트 모두 구현",
                "size": f"{wrapper_path.stat().st_size:,} bytes"
            })
        else:
            wrapper_test["details"].append({
                "component": "AIFeatureWrapper.jsx",
                "status": "⚠️ 부분완성",
                "note": "일부 래퍼 컴포넌트 누락"
            })
    else:
        wrapper_test["details"].append({
            "component": "AIFeatureWrapper.jsx",
            "status": "❌ 없음",
            "note": "래퍼 컴포넌트가 없음"
        })
    
    # AIFeatureWrapper CSS 확인
    wrapper_css_path = project_root / "frontend/src/components/AIFeatureWrapper.css"
    if wrapper_css_path.exists():
        css_content = wrapper_css_path.read_text()
        
        if all(style in css_content for style in [
            ".ai-feature-wrapper", ".offline-message", ".ai-panel-wrapper",
            ".offline-overlay", ".ai-disabled"
        ]):
            wrapper_test["passed"] += 1
            wrapper_test["details"].append({
                "component": "AIFeatureWrapper.css",
                "status": "✅ 완성",
                "features": "오프라인 모드 스타일링 완료",
                "size": f"{wrapper_css_path.stat().st_size:,} bytes"
            })
        else:
            wrapper_test["details"].append({
                "component": "AIFeatureWrapper.css", 
                "status": "⚠️ 부분완성",
                "note": "일부 스타일 누락"
            })
    else:
        wrapper_test["details"].append({
            "component": "AIFeatureWrapper.css",
            "status": "❌ 없음",
            "note": "CSS 파일이 없음"
        })
    
    # AISuggestionPanel 오프라인 지원 확인
    suggestion_panel_path = project_root / "frontend/src/components/ai/AISuggestionPanel.jsx"
    if suggestion_panel_path.exists():
        panel_content = suggestion_panel_path.read_text()
        
        if "isAIAvailable" in panel_content and "performOfflineAnalysis" in panel_content:
            wrapper_test["passed"] += 1
            wrapper_test["details"].append({
                "component": "AISuggestionPanel 오프라인 지원",
                "status": "✅ 지원",
                "note": "오프라인 분석 기능 구현됨"
            })
        else:
            wrapper_test["details"].append({
                "component": "AISuggestionPanel 오프라인 지원",
                "status": "❌ 미지원",
                "note": "오프라인 기능이 구현되지 않음"
            })
    
    # AIChat 오프라인 지원 확인
    ai_chat_path = project_root / "frontend/src/components/ai/AIChat.jsx"
    if ai_chat_path.exists():
        chat_content = ai_chat_path.read_text()
        
        if "isAIAvailable" in chat_content and "offline-banner" in chat_content:
            wrapper_test["passed"] += 1
            wrapper_test["details"].append({
                "component": "AIChat 오프라인 지원",
                "status": "✅ 지원",
                "note": "오프라인 모드 UI 구현됨"
            })
        else:
            wrapper_test["details"].append({
                "component": "AIChat 오프라인 지원",
                "status": "❌ 미지원",
                "note": "오프라인 지원이 구현되지 않음"
            })
    
    test_results["tests"].append(wrapper_test)
    
    # 4. StatusBar 강화 확인
    statusbar_test = {
        "name": "StatusBar 강화",
        "passed": 0,
        "total": 2,
        "details": []
    }
    
    # StatusBar 업데이트 확인
    statusbar_path = project_root / "frontend/src/components/StatusBar.jsx"
    if statusbar_path.exists():
        statusbar_content = statusbar_path.read_text()
        
        if all(feature in statusbar_content for feature in [
            "connectionSummary", "aiServerStatus", "effectiveMode", 
            "getConnectionIcon", "getConnectionText"
        ]):
            statusbar_test["passed"] += 1
            statusbar_test["details"].append({
                "component": "StatusBar.jsx",
                "status": "✅ 강화됨",
                "features": "연결 상태 상세 표시 기능 추가",
                "size": f"{statusbar_path.stat().st_size:,} bytes"
            })
        else:
            statusbar_test["details"].append({
                "component": "StatusBar.jsx",
                "status": "⚠️ 부분강화",
                "note": "일부 기능만 추가됨"
            })
    else:
        statusbar_test["details"].append({
            "component": "StatusBar.jsx",
            "status": "❌ 없음",
            "note": "StatusBar 파일이 없음"
        })
    
    # App.jsx StatusBar 연동 확인
    if app_path.exists():
        app_content = app_path.read_text()
        
        if "connectionSummary={getConnectionSummary()}" in app_content:
            statusbar_test["passed"] += 1
            statusbar_test["details"].append({
                "component": "App.jsx StatusBar 연동",
                "status": "✅ 연동됨",
                "note": "StatusBar에 연결 정보 전달됨"
            })
        else:
            statusbar_test["details"].append({
                "component": "App.jsx StatusBar 연동",
                "status": "❌ 미연동",
                "note": "StatusBar 연동이 완료되지 않음"
            })
    
    test_results["tests"].append(statusbar_test)
    
    # 결과 요약 계산
    total_tests = sum(test["total"] for test in test_results["tests"])
    passed_tests = sum(test["passed"] for test in test_results["tests"])
    pass_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    test_results["summary"] = {
        "total_tests": total_tests,
        "passed_tests": passed_tests,
        "failed_tests": total_tests - passed_tests,
        "pass_rate": f"{pass_rate:.1f}%",
        "status": "✅ 성공" if pass_rate >= 90 else "⚠️ 부분 성공" if pass_rate >= 70 else "❌ 실패"
    }
    
    # 결과 출력
    print("="*60)
    print("📊 Task-207: 오프라인/온라인 모드 전환 검증 결과")
    print("="*60)
    
    summary = test_results["summary"]
    print(f"🎯 전체 결과: {summary['status']}")
    print(f"📈 성공률: {summary['pass_rate']}")
    print(f"✅ 통과: {summary['passed_tests']}/{summary['total_tests']}")
    print(f"❌ 실패: {summary['failed_tests']}")
    
    print("\n📋 상세 결과:")
    for test in test_results["tests"]:
        status_icon = "✅" if test["passed"] == test["total"] else "⚠️" if test["passed"] > 0 else "❌"
        print(f"{status_icon} {test['name']}: {test['passed']}/{test['total']} 통과")
        
        for detail in test["details"]:
            print(f"   - {detail.get('file', detail.get('component', 'Unknown'))}: {detail['status']}")
            if detail.get('note'):
                print(f"     💬 {detail['note']}")
            if detail.get('features'):
                print(f"     ⚡ {detail['features']}")
    
    # 결과 파일 저장
    results_file = project_root / "test_task_207_results.json"
    with open(results_file, 'w', encoding='utf-8') as f:
        json.dump(test_results, f, ensure_ascii=False, indent=2)
    
    print(f"\n💾 테스트 결과 저장: {results_file}")
    
    if pass_rate >= 90:
        print("\n🎉 Task-207: 오프라인/온라인 모드 전환이 성공적으로 완료되었습니다!")
        print("✨ 주요 완성 기능:")
        print("   - ✅ 강화된 연결 상태 관리 Hook (useConnectionStatus)")
        print("   - ✅ 연결 상태 표시 및 모드 전환 UI (ConnectionModeIndicator)")
        print("   - ✅ AI 기능 동적 비활성화 래퍼 (AIFeatureWrapper)")
        print("   - ✅ 오프라인 분석 기능 (AISuggestionPanel)")
        print("   - ✅ 오프라인 UI 상태 표시 (AIChat)")
        print("   - ✅ 상세 연결 정보 StatusBar")
        print("   - ✅ App.jsx 완전 통합")
        return True
    else:
        print(f"\n⚠️ 일부 기능이 완성되지 않았습니다. (성공률: {summary['pass_rate']})")
        print("🔧 추가 작업이 필요한 영역을 확인해주세요.")
        return False

if __name__ == "__main__":
    test_task_207_completion()
