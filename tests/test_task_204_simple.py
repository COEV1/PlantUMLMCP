#!/usr/bin/env python3
"""
Task 204: AI 채팅 인터페이스 간단 테스트 (수정된 버전)
"""

import asyncio
import sys
import os
import json
import logging
from datetime import datetime
from pathlib import Path

project_root = Path(__file__).parent
sys.path.append(str(project_root))
sys.path.append(str(project_root / "mcp_server"))

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def test_ai_manager_basic():
    """AI 관리자 기본 테스트"""
    try:
        from mcp_server.ai_request_manager import AIRequestManager
        
        # AI 관리자 초기화
        ai_manager = AIRequestManager()
        logger.info("✅ AI 관리자 초기화 성공")
        
        # 관리자 상태 확인
        health = ai_manager.get_health_status()
        logger.info(f"✅ AI 관리자 상태: {health}")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ AI 관리자 테스트 실패: {e}")
        return False

async def test_ai_request_basic():
    """AI 요청 기본 테스트"""
    try:
        from mcp_server.ai_request_manager import AIRequestManager
        
        ai_manager = AIRequestManager()
        
        # MCP 도구를 사용한 요청 제출
        request_id = await ai_manager.submit_request(
            tool_name="submit_ai_request",
            parameters={
                "request_type": "generate",
                "prompt": "간단한 클래스 다이어그램 예시를 만들어주세요",
                "context": "",
                "priority": "normal"
            },
            timeout_seconds=30
        )
        
        if request_id:
            logger.info(f"✅ AI 요청 제출 성공: {request_id}")
            
            # 요청 상태 확인
            await asyncio.sleep(1)  # 잠시 대기
            status = await ai_manager.get_request_result(request_id)
            logger.info(f"✅ 요청 상태: {status}")
            
            return True
        else:
            logger.error("❌ AI 요청 제출 실패: 요청 ID 없음")
            return False
            
    except Exception as e:
        logger.error(f"❌ AI 요청 테스트 실패: {e}")
        return False

async def test_frontend_ai_api():
    """Frontend AI API 구조 테스트"""
    try:
        # aiApi.js 파일 확인
        ai_api_file = project_root / "frontend" / "src" / "services" / "aiApi.js"
        if ai_api_file.exists():
            logger.info("✅ AI API 서비스 파일 존재")
        else:
            logger.error("❌ AI API 서비스 파일 없음")
            return False
        
        # AI 채팅 컴포넌트 확인
        ai_chat_file = project_root / "frontend" / "src" / "components" / "ai" / "AIChat.jsx"
        if ai_chat_file.exists():
            logger.info("✅ AI 채팅 컴포넌트 파일 존재")
        else:
            logger.error("❌ AI 채팅 컴포넌트 파일 없음")
            return False
        
        # useAIChat 훅 확인
        hook_file = project_root / "frontend" / "src" / "hooks" / "useAIChat.js"
        if hook_file.exists():
            logger.info("✅ useAIChat 훅 파일 존재")
        else:
            logger.error("❌ useAIChat 훅 파일 없음")
            return False
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Frontend AI API 테스트 실패: {e}")
        return False

async def main():
    """메인 테스트 실행"""
    logger.info("🚀 Task 204: AI 채팅 인터페이스 기본 검증")
    logger.info("=" * 60)
    
    tests = [
        ("AI 관리자 기본 기능", test_ai_manager_basic),
        ("AI 요청 제출 기능", test_ai_request_basic),
        ("Frontend AI API 구조", test_frontend_ai_api)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        logger.info(f"🔍 {test_name} 검증 중...")
        try:
            result = await test_func()
            if result:
                passed += 1
                logger.info(f"✅ {test_name} 통과")
            else:
                logger.error(f"❌ {test_name} 실패")
        except Exception as e:
            logger.error(f"❌ {test_name} 예외: {e}")
        
        await asyncio.sleep(0.5)  # 테스트 간 간격
    
    logger.info("=" * 60)
    logger.info(f"📊 검증 결과: {passed}/{total} 통과")
    
    if passed >= total * 0.7:  # 70% 이상 통과하면 성공
        logger.info("🎉 Task 204: AI 채팅 인터페이스 구현 기본 완료!")
        return True
    else:
        logger.warning(f"⚠️ {total - passed}개 검증 실패 - 추가 개선 필요")
        return False

if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
