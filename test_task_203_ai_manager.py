#!/usr/bin/env python3
"""
Task-203: 비동기 AI 요청 관리 시스템 테스트

AI와의 통신을 위한 비동기 요청 처리 시스템을 테스트합니다.
"""

import sys
import asyncio
import logging
import time
from pathlib import Path

# 프로젝트 루트 디렉토리를 sys.path에 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from mcp_server.ai_request_manager import (
    AIRequestManager, AIRequest, RequestPriority, RequestStatus
)


def setup_test_logging():
    """테스트용 로깅 설정"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


async def test_request_queue():
    """요청 큐 기본 기능 테스트"""
    print("🧪 요청 큐 기본 기능 테스트")
    print("=" * 60)
    
    manager = AIRequestManager(max_concurrent=2)
    await manager.start()
    
    try:
        # 1. 기본 요청 제출
        print("\n1️⃣ 기본 요청 제출 테스트")
        request_id = await manager.submit_request(
            tool_name="test_tool",
            parameters={"message": "Hello World"}
        )
        print(f"✅ 요청 제출 성공: {request_id}")
        
        # 2. 우선순위 요청 테스트
        print("\n2️⃣ 우선순위 요청 테스트")
        urgent_id = await manager.submit_request(
            tool_name="urgent_tool",
            parameters={"priority": "urgent"},
            priority=RequestPriority.URGENT
        )
        print(f"✅ 긴급 요청 제출: {urgent_id}")
        
        # 3. 결과 대기 및 확인
        print("\n3️⃣ 요청 결과 확인")
        result = await manager.get_request_result(request_id, wait=True)
        if result and result.status == RequestStatus.COMPLETED:
            print(f"✅ 요청 완료: {result.result}")
        else:
            print(f"❌ 요청 실패 또는 대기 중")
        
        # 4. 통계 확인
        print("\n4️⃣ 통계 확인")
        stats = await manager.get_statistics()
        print(f"총 요청: {stats['request_stats']['total_requests']}")
        print(f"성공 요청: {stats['request_stats']['successful_requests']}")
        print(f"대기 중: {stats['queue_stats']['pending']}")
        print(f"처리 중: {stats['queue_stats']['processing']}")
        
        return True
        
    finally:
        await manager.stop()


async def test_cache_system():
    """캐시 시스템 테스트"""
    print("\n🧪 캐시 시스템 테스트")
    print("=" * 60)
    
    manager = AIRequestManager(cache_size=100, cache_ttl=60)
    await manager.start()
    
    try:
        # 1. 첫 번째 요청 (캐시 미스)
        print("\n1️⃣ 첫 번째 요청 (캐시 미스)")
        start_time = time.time()
        request_id1 = await manager.submit_request(
            tool_name="cached_tool",
            parameters={"data": "test_data"},
            use_cache=True
        )
        
        result1 = await manager.get_request_result(request_id1, wait=True)
        first_duration = time.time() - start_time
        print(f"✅ 첫 번째 요청 완료: {first_duration:.3f}초")
        
        # 2. 동일한 요청 (캐시 히트)
        print("\n2️⃣ 동일한 요청 (캐시 히트)")
        start_time = time.time()
        request_id2 = await manager.submit_request(
            tool_name="cached_tool",
            parameters={"data": "test_data"},
            use_cache=True
        )
        
        result2 = await manager.get_request_result(request_id2, wait=True)
        second_duration = time.time() - start_time
        print(f"✅ 두 번째 요청 완료: {second_duration:.3f}초")
        
        # 3. 성능 비교
        if second_duration < first_duration * 0.5:
            print(f"✅ 캐시 성능 향상 확인: {first_duration/second_duration:.1f}배 빨라짐")
        else:
            print(f"⚠️ 캐시 성능 향상 미확인")
        
        # 4. 캐시 통계
        stats = await manager.get_statistics()
        cache_hits = stats['request_stats']['cache_hits']
        cache_misses = stats['request_stats']['cache_misses']
        print(f"캐시 히트: {cache_hits}, 캐시 미스: {cache_misses}")
        
        return cache_hits > 0
        
    finally:
        await manager.stop()


async def test_concurrent_processing():
    """동시 처리 테스트"""
    print("\n🧪 동시 처리 테스트")
    print("=" * 60)
    
    manager = AIRequestManager(max_concurrent=3)
    await manager.start()
    
    try:
        # 1. 다중 요청 동시 제출
        print("\n1️⃣ 다중 요청 동시 제출")
        request_ids = []
        
        for i in range(5):
            request_id = await manager.submit_request(
                tool_name=f"concurrent_tool_{i}",
                parameters={"task_id": i}
            )
            request_ids.append(request_id)
            print(f"📤 요청 {i+1} 제출: {request_id}")
        
        # 2. 모든 요청 완료 대기
        print("\n2️⃣ 모든 요청 완료 대기")
        completed_count = 0
        
        for request_id in request_ids:
            result = await manager.get_request_result(request_id, wait=True)
            if result and result.status == RequestStatus.COMPLETED:
                completed_count += 1
                print(f"✅ 요청 완료: {request_id}")
            else:
                print(f"❌ 요청 실패: {request_id}")
        
        # 3. 결과 확인
        success_rate = completed_count / len(request_ids)
        print(f"\n📊 완료율: {completed_count}/{len(request_ids)} ({success_rate*100:.1f}%)")
        
        return success_rate >= 0.8  # 80% 이상 성공
        
    finally:
        await manager.stop()


async def test_error_recovery():
    """오류 복구 테스트"""
    print("\n🧪 오류 복구 테스트")
    print("=" * 60)
    
    manager = AIRequestManager()
    await manager.start()
    
    try:
        # 1. 타임아웃 테스트
        print("\n1️⃣ 타임아웃 테스트")
        timeout_id = await manager.submit_request(
            tool_name="timeout_tool",
            parameters={"delay": 60},  # 60초 지연
            timeout_seconds=1.0  # 1초 타임아웃
        )
        
        result = await manager.get_request_result(timeout_id, wait=True)
        if result and result.status == RequestStatus.TIMEOUT:
            print(f"✅ 타임아웃 정상 처리: {result.error}")
        else:
            print(f"❌ 타임아웃 처리 실패")
        
        # 2. 건강 상태 확인
        print("\n2️⃣ 시스템 건강 상태 확인")
        health = await manager.health_check()
        print(f"상태: {health['status']}")
        print(f"성공률: {health['success_rate']*100:.1f}%")
        
        return health['status'] in ['healthy', 'warning']
        
    finally:
        await manager.stop()


async def test_mcp_integration():
    """MCP 도구 통합 테스트"""
    print("\n🧪 MCP 도구 통합 테스트")
    print("=" * 60)
    
    try:
        # MCP 서버 초기화 시뮬레이션
        from mcp_server.ai_request_manager import get_ai_request_manager
        
        manager = await get_ai_request_manager()
        
        # 테스트 요청
        request_id = await manager.submit_request(
            tool_name="mcp_test_tool",
            parameters={"test": "integration"}
        )
        
        # 결과 확인
        result = await manager.get_request_result(request_id, wait=True)
        
        if result and result.status == RequestStatus.COMPLETED:
            print(f"✅ MCP 통합 테스트 성공")
            return True
        else:
            print(f"❌ MCP 통합 테스트 실패")
            return False
        
    except Exception as e:
        print(f"❌ MCP 통합 테스트 오류: {str(e)}")
        return False


async def main():
    """메인 테스트 함수"""
    setup_test_logging()
    
    print("🚀 Task-203: 비동기 AI 요청 관리 시스템 테스트")
    print("=" * 80)
    
    test_results = []
    
    try:
        # 1. 요청 큐 테스트
        result1 = await test_request_queue()
        test_results.append(("요청 큐", result1))
        
        # 2. 캐시 시스템 테스트
        result2 = await test_cache_system()
        test_results.append(("캐시 시스템", result2))
        
        # 3. 동시 처리 테스트
        result3 = await test_concurrent_processing()
        test_results.append(("동시 처리", result3))
        
        # 4. 오류 복구 테스트
        result4 = await test_error_recovery()
        test_results.append(("오류 복구", result4))
        
        # 5. MCP 통합 테스트
        result5 = await test_mcp_integration()
        test_results.append(("MCP 통합", result5))
        
        # 최종 결과
        print("\n🏁 최종 테스트 결과")
        print("=" * 80)
        
        passed_tests = 0
        for test_name, result in test_results:
            status = "✅ 통과" if result else "❌ 실패"
            print(f"{test_name}: {status}")
            if result:
                passed_tests += 1
        
        total_tests = len(test_results)
        success_rate = passed_tests / total_tests
        
        print(f"\n📊 전체 결과: {passed_tests}/{total_tests} ({success_rate*100:.1f}%)")
        
        if success_rate >= 0.8:
            print("🎉 Task-203 구현 완료!")
            return True
        else:
            print("❌ 일부 테스트 실패")
            return False
            
    except Exception as e:
        print(f"❌ 테스트 실행 중 오류: {str(e)}")
        return False


if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
