import { useState, useEffect, useCallback } from 'react';
import { aiAPI } from '../services/aiApi';

/**
 * 네트워크 및 AI 서버 연결 상태 관리 Hook
 * 
 * 기능:
 * - 네트워크 연결 상태 실시간 감지
 * - AI 서버 연결 상태 주기적 확인
 * - 모드 전환 시 UI 상태 관리
 * - 연결 복구 자동 재시도
 */
const useConnectionStatus = () => {
  const [isOnline, setIsOnline] = useState(navigator.onLine);
  const [aiServerStatus, setAiServerStatus] = useState('unknown'); // 'connected', 'disconnected', 'checking', 'unknown'
  const [connectionMode, setConnectionMode] = useState('auto'); // 'online', 'offline', 'auto'
  const [lastConnectedTime, setLastConnectedTime] = useState(null);
  const [reconnectAttempts, setReconnectAttempts] = useState(0);
  const [isCheckingConnection, setIsCheckingConnection] = useState(false);

  // 네트워크 상태 이벤트 리스너
  useEffect(() => {
    const handleOnline = () => {
      setIsOnline(true);
      setReconnectAttempts(0);
      // 네트워크 복구 시 AI 서버 상태 다시 확인
      checkAIServerStatus();
    };

    const handleOffline = () => {
      setIsOnline(false);
      setAiServerStatus('disconnected');
    };

    window.addEventListener('online', handleOnline);
    window.addEventListener('offline', handleOffline);

    return () => {
      window.removeEventListener('online', handleOnline);
      window.removeEventListener('offline', handleOffline);
    };
  }, []);

  // AI 서버 연결 상태 확인 함수
  const checkAIServerStatus = useCallback(async () => {
    if (!isOnline) {
      setAiServerStatus('disconnected');
      return false;
    }

    setIsCheckingConnection(true);
    setAiServerStatus('checking');

    try {
      // AI 서버 건강 상태 확인
      const response = await fetch('/api/ai/health', {
        method: 'GET',
        timeout: 5000,
        headers: {
          'Content-Type': 'application/json'
        }
      });

      if (response.ok) {
        const healthData = await response.json();
        
        if (healthData.status === 'healthy') {
          setAiServerStatus('connected');
          setLastConnectedTime(new Date());
          setReconnectAttempts(0);
          setIsCheckingConnection(false);
          return true;
        } else {
          throw new Error(`AI 서버 상태: ${healthData.status}`);
        }
      } else {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }
    } catch (error) {
      console.warn('AI 서버 연결 실패:', error.message);
      setAiServerStatus('disconnected');
      setReconnectAttempts(prev => prev + 1);
      setIsCheckingConnection(false);
      return false;
    }
  }, [isOnline]);

  // 자동 재연결 시도
  const attemptReconnection = useCallback(async () => {
    if (reconnectAttempts >= 5) {
      console.log('최대 재연결 시도 횟수 초과');
      return false;
    }

    console.log(`AI 서버 재연결 시도 ${reconnectAttempts + 1}/5`);
    return await checkAIServerStatus();
  }, [reconnectAttempts, checkAIServerStatus]);

  // 주기적 AI 서버 상태 확인 (30초마다)
  useEffect(() => {
    if (!isOnline) return;

    const interval = setInterval(() => {
      if (aiServerStatus === 'disconnected' && reconnectAttempts < 5) {
        attemptReconnection();
      } else if (aiServerStatus === 'connected') {
        // 연결 상태일 때도 주기적으로 확인
        checkAIServerStatus();
      }
    }, 30000);

    return () => clearInterval(interval);
  }, [isOnline, aiServerStatus, reconnectAttempts, attemptReconnection, checkAIServerStatus]);

  // 초기 AI 서버 상태 확인
  useEffect(() => {
    if (isOnline && aiServerStatus === 'unknown') {
      checkAIServerStatus();
    }
  }, [isOnline, aiServerStatus, checkAIServerStatus]);

  // 연결 모드 결정
  const getEffectiveMode = useCallback(() => {
    if (connectionMode === 'offline') return 'offline';
    if (connectionMode === 'online') return 'online';
    
    // auto 모드일 때
    if (!isOnline) return 'offline';
    if (aiServerStatus === 'connected') return 'online';
    return 'offline';
  }, [connectionMode, isOnline, aiServerStatus]);

  // AI 기능 가용성 확인
  const isAIAvailable = useCallback(() => {
    const mode = getEffectiveMode();
    return mode === 'online' && aiServerStatus === 'connected';
  }, [getEffectiveMode, aiServerStatus]);

  // 수동 모드 설정
  const setManualMode = useCallback((mode) => {
    setConnectionMode(mode);
    
    if (mode === 'online' && isOnline && aiServerStatus !== 'connected') {
      // 온라인 모드로 강제 전환 시 AI 서버 상태 다시 확인
      checkAIServerStatus();
    }
  }, [isOnline, aiServerStatus, checkAIServerStatus]);

  // 강제 재연결
  const forceReconnect = useCallback(async () => {
    setReconnectAttempts(0);
    return await checkAIServerStatus();
  }, [checkAIServerStatus]);

  // 연결 상태 요약 정보
  const getConnectionSummary = useCallback(() => {
    const effectiveMode = getEffectiveMode();
    const aiAvailable = isAIAvailable();
    
    return {
      mode: effectiveMode,
      network: isOnline ? 'connected' : 'disconnected',
      aiServer: aiServerStatus,
      aiAvailable,
      lastConnected: lastConnectedTime,
      reconnectAttempts,
      isChecking: isCheckingConnection,
      canUseAI: aiAvailable,
      canUsePlantUML: true, // PlantUML은 항상 사용 가능
      statusText: aiAvailable ? 
        'AI 기능 사용 가능' : 
        isOnline ? 
          'AI 서버 연결 안됨 (오프라인 모드)' : 
          '네트워크 연결 안됨 (오프라인 모드)'
    };
  }, [getEffectiveMode, isAIAvailable, isOnline, aiServerStatus, lastConnectedTime, reconnectAttempts, isCheckingConnection]);

  return {
    // 상태
    isOnline,
    aiServerStatus,
    connectionMode,
    effectiveMode: getEffectiveMode(),
    isAIAvailable: isAIAvailable(),
    lastConnectedTime,
    reconnectAttempts,
    isCheckingConnection,
    
    // 액션
    checkAIServerStatus,
    setManualMode,
    forceReconnect,
    
    // 유틸리티
    getConnectionSummary
  };
};

export default useConnectionStatus;
