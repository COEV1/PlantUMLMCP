"""
비동기 AI 요청 관리 시스템

AI와의 통신을 효율적으로 관리하는 비동기 시스템입니다.
요청 큐, 타임아웃 관리, 응답 캐싱, 오류 복구 기능을 제공합니다.
"""

import asyncio
import uuid
import time
import logging
from typing import Dict, Any, Optional, Callable, List
from enum import Enum
from dataclasses import dataclass, field
from datetime import datetime, timedelta
import json
import hashlib

logger = logging.getLogger(__name__)


class RequestStatus(Enum):
    """AI 요청 상태"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    TIMEOUT = "timeout"
    CANCELLED = "cancelled"


class RequestPriority(Enum):
    """요청 우선순위"""
    LOW = 1
    NORMAL = 2
    HIGH = 3
    URGENT = 4


@dataclass
class AIRequest:
    """AI 요청 객체"""
    id: str
    tool_name: str
    parameters: Dict[str, Any]
    priority: RequestPriority = RequestPriority.NORMAL
    timeout_seconds: float = 30.0
    created_at: datetime = field(default_factory=datetime.now)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    status: RequestStatus = RequestStatus.PENDING
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    retry_count: int = 0
    max_retries: int = 3
    callback: Optional[Callable] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """딕셔너리로 변환 (직렬화용)"""
        return {
            "id": self.id,
            "tool_name": self.tool_name,
            "parameters": self.parameters,
            "priority": self.priority.value,
            "timeout_seconds": self.timeout_seconds,
            "created_at": self.created_at.isoformat(),
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "status": self.status.value,
            "result": self.result,
            "error": self.error,
            "retry_count": self.retry_count,
            "max_retries": self.max_retries
        }

    def get_cache_key(self) -> str:
        """캐싱용 키 생성"""
        # 도구명과 파라미터를 조합하여 해시 생성
        cache_data = {
            "tool_name": self.tool_name,
            "parameters": self.parameters
        }
        cache_string = json.dumps(cache_data, sort_keys=True, ensure_ascii=False)
        return hashlib.md5(cache_string.encode()).hexdigest()

    def is_expired(self) -> bool:
        """요청이 타임아웃되었는지 확인"""
        if self.started_at is None:
            return False
        
        elapsed = datetime.now() - self.started_at
        return elapsed.total_seconds() > self.timeout_seconds


@dataclass
class CacheEntry:
    """캐시 엔트리"""
    data: Dict[str, Any]
    created_at: datetime
    expires_at: datetime
    access_count: int = 0
    last_accessed: datetime = field(default_factory=datetime.now)
    
    def is_expired(self) -> bool:
        """캐시가 만료되었는지 확인"""
        return datetime.now() > self.expires_at
    
    def access(self) -> Dict[str, Any]:
        """캐시 접근 (통계 업데이트)"""
        self.access_count += 1
        self.last_accessed = datetime.now()
        return self.data


class AIRequestQueue:
    """AI 요청 큐 관리"""
    
    def __init__(self, max_concurrent: int = 5):
        self.max_concurrent = max_concurrent
        self.pending_requests: List[AIRequest] = []
        self.processing_requests: Dict[str, AIRequest] = {}
        self.completed_requests: Dict[str, AIRequest] = {}
        self._lock = asyncio.Lock()
        
    async def add_request(self, request: AIRequest) -> str:
        """요청을 큐에 추가"""
        async with self._lock:
            # 우선순위에 따라 정렬하여 삽입
            insert_index = 0
            for i, pending_req in enumerate(self.pending_requests):
                if request.priority.value <= pending_req.priority.value:
                    insert_index = i + 1
                else:
                    break
            
            self.pending_requests.insert(insert_index, request)
            logger.info(f"🔄 요청 추가: {request.id} (우선순위: {request.priority.name})")
            
        return request.id
    
    async def get_next_request(self) -> Optional[AIRequest]:
        """다음 처리할 요청 가져오기"""
        async with self._lock:
            if not self.pending_requests:
                return None
            
            if len(self.processing_requests) >= self.max_concurrent:
                return None
            
            request = self.pending_requests.pop(0)
            request.status = RequestStatus.PROCESSING
            request.started_at = datetime.now()
            self.processing_requests[request.id] = request
            
            logger.info(f"🚀 요청 처리 시작: {request.id}")
            return request
    
    async def complete_request(self, request_id: str, result: Dict[str, Any], error: Optional[str] = None):
        """요청 완료 처리"""
        async with self._lock:
            if request_id in self.processing_requests:
                request = self.processing_requests.pop(request_id)
                request.completed_at = datetime.now()
                request.result = result
                request.error = error
                request.status = RequestStatus.COMPLETED if error is None else RequestStatus.FAILED
                
                self.completed_requests[request_id] = request
                
                if error:
                    logger.error(f"❌ 요청 실패: {request_id} - {error}")
                else:
                    logger.info(f"✅ 요청 완료: {request_id}")
                
                # 콜백 실행
                if request.callback:
                    try:
                        await request.callback(request)
                    except Exception as e:
                        logger.error(f"❌ 콜백 실행 오류: {e}")
    
    async def cancel_request(self, request_id: str) -> bool:
        """요청 취소"""
        async with self._lock:
            # 대기 중인 요청에서 찾기
            for i, request in enumerate(self.pending_requests):
                if request.id == request_id:
                    request.status = RequestStatus.CANCELLED
                    self.pending_requests.pop(i)
                    self.completed_requests[request_id] = request
                    logger.info(f"🚫 요청 취소: {request_id}")
                    return True
            
            # 처리 중인 요청은 취소 표시만
            if request_id in self.processing_requests:
                self.processing_requests[request_id].status = RequestStatus.CANCELLED
                logger.info(f"🚫 처리 중 요청 취소 표시: {request_id}")
                return True
        
        return False
    
    async def get_request_status(self, request_id: str) -> Optional[AIRequest]:
        """요청 상태 조회"""
        async with self._lock:
            # 처리 중 요청
            if request_id in self.processing_requests:
                return self.processing_requests[request_id]
            
            # 완료된 요청
            if request_id in self.completed_requests:
                return self.completed_requests[request_id]
            
            # 대기 중 요청
            for request in self.pending_requests:
                if request.id == request_id:
                    return request
        
        return None
    
    async def cleanup_old_requests(self, max_age_hours: int = 24):
        """오래된 완료 요청 정리"""
        async with self._lock:
            cutoff_time = datetime.now() - timedelta(hours=max_age_hours)
            
            to_remove = []
            for request_id, request in self.completed_requests.items():
                if request.completed_at and request.completed_at < cutoff_time:
                    to_remove.append(request_id)
            
            for request_id in to_remove:
                del self.completed_requests[request_id]
            
            if to_remove:
                logger.info(f"🧹 오래된 요청 {len(to_remove)}개 정리 완료")


class AIResponseCache:
    """AI 응답 캐시 관리"""
    
    def __init__(self, max_size: int = 1000, default_ttl_seconds: int = 3600):
        self.max_size = max_size
        self.default_ttl_seconds = default_ttl_seconds
        self.cache: Dict[str, CacheEntry] = {}
        self._lock = asyncio.Lock()
        
    async def get(self, cache_key: str) -> Optional[Dict[str, Any]]:
        """캐시에서 데이터 조회"""
        async with self._lock:
            if cache_key not in self.cache:
                return None
            
            entry = self.cache[cache_key]
            if entry.is_expired():
                del self.cache[cache_key]
                logger.debug(f"🗑️ 만료된 캐시 삭제: {cache_key}")
                return None
            
            data = entry.access()
            logger.debug(f"💾 캐시 히트: {cache_key} (접근 횟수: {entry.access_count})")
            return data
    
    async def set(self, cache_key: str, data: Dict[str, Any], ttl_seconds: Optional[int] = None) -> bool:
        """캐시에 데이터 저장"""
        async with self._lock:
            if len(self.cache) >= self.max_size:
                await self._evict_oldest()
            
            ttl = ttl_seconds or self.default_ttl_seconds
            expires_at = datetime.now() + timedelta(seconds=ttl)
            
            entry = CacheEntry(
                data=data,
                created_at=datetime.now(),
                expires_at=expires_at
            )
            
            self.cache[cache_key] = entry
            logger.debug(f"💾 캐시 저장: {cache_key} (TTL: {ttl}초)")
            return True
    
    async def invalidate(self, cache_key: str) -> bool:
        """특정 캐시 무효화"""
        async with self._lock:
            if cache_key in self.cache:
                del self.cache[cache_key]
                logger.debug(f"🗑️ 캐시 무효화: {cache_key}")
                return True
            return False
    
    async def clear(self):
        """모든 캐시 삭제"""
        async with self._lock:
            cache_count = len(self.cache)
            self.cache.clear()
            logger.info(f"🗑️ 전체 캐시 삭제: {cache_count}개 항목")
    
    async def _evict_oldest(self):
        """가장 오래된 캐시 항목 제거"""
        if not self.cache:
            return
        
        oldest_key = min(self.cache.keys(), key=lambda k: self.cache[k].created_at)
        del self.cache[oldest_key]
        logger.debug(f"🗑️ 용량 초과로 캐시 제거: {oldest_key}")
    
    async def get_stats(self) -> Dict[str, Any]:
        """캐시 통계 조회"""
        async with self._lock:
            total_entries = len(self.cache)
            total_access_count = sum(entry.access_count for entry in self.cache.values())
            
            return {
                "total_entries": total_entries,
                "max_size": self.max_size,
                "total_access_count": total_access_count,
                "hit_rate": 0.0  # 별도 추적 필요
            }



class AIRequestManager:
    """AI 요청 통합 관리 시스템"""
    
    def __init__(self, 
                 max_concurrent: int = 5,
                 cache_size: int = 1000,
                 cache_ttl: int = 3600,
                 default_timeout: float = 30.0):
        self.max_concurrent = max_concurrent
        self.default_timeout = default_timeout
        
        # 핵심 컴포넌트 초기화
        self.queue = AIRequestQueue(max_concurrent)
        self.cache = AIResponseCache(cache_size, cache_ttl)
        
        # 처리 루프 상태
        self.is_running = False
        self.processing_task: Optional[asyncio.Task] = None
        
        # 통계
        self.stats = {
            "total_requests": 0,
            "successful_requests": 0,
            "failed_requests": 0,
            "cache_hits": 0,
            "cache_misses": 0
        }
        
        logger.info(f"🚀 AI 요청 관리자 초기화 완료 (동시 처리: {max_concurrent})")
    
    async def start(self):
        """요청 처리 시작"""
        if self.is_running:
            logger.warning("⚠️ AI 요청 관리자가 이미 실행 중입니다")
            return
        
        self.is_running = True
        self.processing_task = asyncio.create_task(self._processing_loop())
        logger.info("🚀 AI 요청 처리 루프 시작")
    
    async def stop(self):
        """요청 처리 중지"""
        if not self.is_running:
            return
        
        self.is_running = False
        if self.processing_task:
            self.processing_task.cancel()
            try:
                await self.processing_task
            except asyncio.CancelledError:
                pass
        
        logger.info("⏹️ AI 요청 처리 루프 중지")
    
    async def submit_request(self, 
                           tool_name: str,
                           parameters: Dict[str, Any],
                           priority: RequestPriority = RequestPriority.NORMAL,
                           timeout_seconds: Optional[float] = None,
                           use_cache: bool = True,
                           callback: Optional[Callable] = None) -> str:
        """AI 요청 제출"""
        
        # 요청 객체 생성
        request = AIRequest(
            id=str(uuid.uuid4()),
            tool_name=tool_name,
            parameters=parameters,
            priority=priority,
            timeout_seconds=timeout_seconds or self.default_timeout,
            callback=callback
        )
        
        # 캐시 확인
        if use_cache:
            cache_key = request.get_cache_key()
            cached_result = await self.cache.get(cache_key)
            if cached_result:
                self.stats["cache_hits"] += 1
                logger.info(f"💾 캐시 히트: {request.id}")
                
                # 즉시 완료 처리
                request.status = RequestStatus.COMPLETED
                request.result = cached_result
                request.completed_at = datetime.now()
                
                if callback:
                    await callback(request)
                
                return request.id
        
        self.stats["cache_misses"] += 1
        self.stats["total_requests"] += 1
        
        # 큐에 추가
        await self.queue.add_request(request)
        return request.id
    
    async def get_request_result(self, request_id: str, wait: bool = False) -> Optional[AIRequest]:
        """요청 결과 조회"""
        request = await self.queue.get_request_status(request_id)
        
        if not request:
            return None
        
        # 대기 모드인 경우 완료될 때까지 대기
        if wait and request.status in [RequestStatus.PENDING, RequestStatus.PROCESSING]:
            max_wait_time = request.timeout_seconds + 5  # 여유 시간
            start_time = time.time()
            
            while request.status in [RequestStatus.PENDING, RequestStatus.PROCESSING]:
                if time.time() - start_time > max_wait_time:
                    logger.warning(f"⏰ 요청 대기 시간 초과: {request_id}")
                    break
                
                await asyncio.sleep(0.1)
                request = await self.queue.get_request_status(request_id)
                if not request:
                    break
        
        return request
    
    async def cancel_request(self, request_id: str) -> bool:
        """요청 취소"""
        return await self.queue.cancel_request(request_id)
    
    async def _processing_loop(self):
        """요청 처리 메인 루프"""
        logger.info("🔄 AI 요청 처리 루프 시작")
        
        while self.is_running:
            try:
                # 다음 요청 가져오기
                request = await self.queue.get_next_request()
                
                if request:
                    # 백그라운드에서 처리
                    asyncio.create_task(self._process_request(request))
                else:
                    # 처리할 요청이 없으면 잠시 대기
                    await asyncio.sleep(0.1)
                
            except asyncio.CancelledError:
                logger.info("🛑 처리 루프 취소됨")
                break
            except Exception as e:
                logger.error(f"❌ 처리 루프 오류: {e}")
                await asyncio.sleep(1)  # 오류 시 잠시 대기
    
    async def _process_request(self, request: AIRequest):
        """개별 요청 처리"""
        try:
            logger.info(f"🔍 요청 처리 중: {request.id} ({request.tool_name})")
            
            # 타임아웃 체크
            if request.is_expired():
                await self._handle_timeout(request)
                return
            
            # 실제 AI 도구 호출 (여기서는 시뮬레이션)
            result = await self._call_ai_tool(request)
            
            # 성공 처리
            if request.status != RequestStatus.CANCELLED:
                await self.queue.complete_request(request.id, result)
                self.stats["successful_requests"] += 1
                
                # 캐시에 저장
                cache_key = request.get_cache_key()
                await self.cache.set(cache_key, result)
            
        except asyncio.TimeoutError:
            await self._handle_timeout(request)
        except Exception as e:
            await self._handle_error(request, str(e))
    
    async def _call_ai_tool(self, request: AIRequest) -> Dict[str, Any]:
        """AI 도구 호출 (실제 구현에서는 MCP 도구 호출)"""
        # 여기서는 시뮬레이션
        await asyncio.sleep(0.5)  # 처리 시간 시뮬레이션
        
        return {
            "success": True,
            "tool": request.tool_name,
            "result": f"처리 완료: {request.tool_name}",
            "processed_at": datetime.now().isoformat()
        }
    
    async def _handle_timeout(self, request: AIRequest):
        """타임아웃 처리"""
        error_msg = f"요청 타임아웃: {request.timeout_seconds}초 초과"
        logger.warning(f"⏰ {error_msg}: {request.id}")
        
        request.status = RequestStatus.TIMEOUT
        await self.queue.complete_request(request.id, {}, error_msg)
        self.stats["failed_requests"] += 1
    
    async def _handle_error(self, request: AIRequest, error: str):
        """오류 처리"""
        logger.error(f"❌ 요청 처리 오류: {request.id} - {error}")
        
        # 재시도 로직
        if request.retry_count < request.max_retries:
            request.retry_count += 1
            logger.info(f"🔄 요청 재시도: {request.id} ({request.retry_count}/{request.max_retries})")
            
            # 다시 큐에 추가
            request.status = RequestStatus.PENDING
            request.started_at = None
            await self.queue.add_request(request)
        else:
            # 최대 재시도 횟수 초과
            await self.queue.complete_request(request.id, {}, error)
            self.stats["failed_requests"] += 1
    
    async def get_statistics(self) -> Dict[str, Any]:
        """통계 정보 조회"""
        cache_stats = await self.cache.get_stats()
        
        return {
            "request_stats": self.stats.copy(),
            "cache_stats": cache_stats,
            "queue_stats": {
                "pending": len(self.queue.pending_requests),
                "processing": len(self.queue.processing_requests),
                "completed": len(self.queue.completed_requests)
            },
            "system_stats": {
                "is_running": self.is_running,
                "max_concurrent": self.max_concurrent,
                "default_timeout": self.default_timeout
            }
        }
    
    async def health_check(self) -> Dict[str, Any]:
        """시스템 상태 점검"""
        stats = await self.get_statistics()
        
        # 건강도 점수 계산
        total_requests = self.stats["total_requests"]
        success_rate = 0.0
        if total_requests > 0:
            success_rate = self.stats["successful_requests"] / total_requests
        
        health_status = "healthy"
        if success_rate < 0.8:
            health_status = "warning"
        if success_rate < 0.5:
            health_status = "critical"
        
        return {
            "status": health_status,
            "success_rate": round(success_rate, 3),
            "is_running": self.is_running,
            "stats": stats,
            "timestamp": datetime.now().isoformat()
        }


# 전역 인스턴스 (싱글톤 패턴)
_ai_request_manager: Optional[AIRequestManager] = None


async def get_ai_request_manager() -> AIRequestManager:
    """AI 요청 관리자 인스턴스 반환 (타임아웃 포함)"""
    global _ai_request_manager
    
    if _ai_request_manager is None:
        try:
            _ai_request_manager = AIRequestManager()
            # 타임아웃을 적용하여 start 메서드 실행
            await asyncio.wait_for(_ai_request_manager.start(), timeout=10.0)
            logger.info("🚀 글로벌 AI 요청 관리자 생성 및 시작")
        except asyncio.TimeoutError:
            logger.error("❌ AI 요청 관리자 시작 타임아웃")
            _ai_request_manager = None
            raise
        except Exception as e:
            logger.error(f"❌ AI 요청 관리자 생성 실패: {e}")
            _ai_request_manager = None
            raise
    
    return _ai_request_manager


async def shutdown_ai_request_manager():
    """AI 요청 관리자 종료"""
    global _ai_request_manager
    
    if _ai_request_manager:
        await _ai_request_manager.stop()
        _ai_request_manager = None
        logger.info("⏹️ 글로벌 AI 요청 관리자 종료")
