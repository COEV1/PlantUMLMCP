import React from 'react';
import { Wifi, WifiOff, Zap, ZapOff, AlertTriangle, CheckCircle, RotateCcw } from 'lucide-react';

/**
 * 연결 상태 표시 및 모드 전환 컴포넌트
 */
const ConnectionModeIndicator = ({
  connectionSummary,
  onModeChange,
  onForceReconnect,
  theme = 'light',
  className = ''
}) => {
  const {
    mode,
    network,
    aiServer,
    aiAvailable,
    lastConnected,
    reconnectAttempts,
    isChecking,
    statusText
  } = connectionSummary;

  // 상태별 아이콘과 색상
  const getStatusIcon = () => {
    if (isChecking) {
      return <RotateCcw size={16} className="animate-spin" />;
    }
    
    if (mode === 'offline') {
      return network === 'connected' ? <ZapOff size={16} /> : <WifiOff size={16} />;
    }
    
    if (aiAvailable) {
      return <CheckCircle size={16} />;
    }
    
    return <AlertTriangle size={16} />;
  };

  const getStatusColor = () => {
    if (isChecking) return 'text-yellow-500';
    if (mode === 'offline') return 'text-gray-500';
    if (aiAvailable) return 'text-green-500';
    return 'text-orange-500';
  };

  const getBadgeColor = () => {
    if (mode === 'offline') return 'bg-gray-100 text-gray-700 border-gray-300';
    if (aiAvailable) return 'bg-green-100 text-green-700 border-green-300';
    return 'bg-orange-100 text-orange-700 border-orange-300';
  };

  // 어두운 테마 색상
  const getDarkStatusColor = () => {
    if (isChecking) return 'text-yellow-400';
    if (mode === 'offline') return 'text-gray-400';
    if (aiAvailable) return 'text-green-400';
    return 'text-orange-400';
  };

  const getDarkBadgeColor = () => {
    if (mode === 'offline') return 'bg-gray-800 text-gray-300 border-gray-600';
    if (aiAvailable) return 'bg-green-900 text-green-300 border-green-700';
    return 'bg-orange-900 text-orange-300 border-orange-700';
  };

  const statusColor = theme === 'dark' ? getDarkStatusColor() : getStatusColor();
  const badgeColor = theme === 'dark' ? getDarkBadgeColor() : getBadgeColor();

  return (
    <div className={`connection-mode-indicator ${theme} ${className}`}>
      {/* 상태 표시 배지 */}
      <div className={`status-badge border rounded-full px-3 py-1 flex items-center gap-2 text-sm font-medium ${badgeColor}`}>
        <span className={statusColor}>
          {getStatusIcon()}
        </span>
        <span>
          {mode === 'offline' ? '오프라인' : aiAvailable ? '온라인' : '제한됨'}
        </span>
      </div>

      {/* 상세 정보 툴팁 */}
      <div className="status-details">
        <div className="status-text text-xs">
          {statusText}
        </div>
        
        {/* 네트워크 상태 */}
        <div className="network-status flex items-center gap-1 text-xs">
          {network === 'connected' ? (
            <Wifi size={12} className="text-green-500" />
          ) : (
            <WifiOff size={12} className="text-red-500" />
          )}
          <span>네트워크: {network === 'connected' ? '연결됨' : '연결 안됨'}</span>
        </div>

        {/* AI 서버 상태 */}
        {network === 'connected' && (
          <div className="ai-status flex items-center gap-1 text-xs">
            {aiServer === 'connected' ? (
              <Zap size={12} className="text-green-500" />
            ) : aiServer === 'checking' ? (
              <RotateCcw size={12} className="text-yellow-500 animate-spin" />
            ) : (
              <ZapOff size={12} className="text-red-500" />
            )}
            <span>AI 서버: {
              aiServer === 'connected' ? '연결됨' :
              aiServer === 'checking' ? '확인중' :
              aiServer === 'disconnected' ? '연결 안됨' : '알 수 없음'
            }</span>
          </div>
        )}

        {/* 재연결 시도 정보 */}
        {reconnectAttempts > 0 && (
          <div className="reconnect-info text-xs text-orange-600">
            재연결 시도: {reconnectAttempts}/5
          </div>
        )}

        {/* 마지막 연결 시간 */}
        {lastConnected && (
          <div className="last-connected text-xs text-gray-500">
            마지막 연결: {new Date(lastConnected).toLocaleTimeString()}
          </div>
        )}
      </div>

      {/* 액션 버튼들 */}
      <div className="action-buttons flex gap-2 mt-2">
        {/* 강제 재연결 버튼 */}
        {network === 'connected' && aiServer !== 'connected' && (
          <button
            onClick={onForceReconnect}
            disabled={isChecking}
            className="reconnect-btn text-xs px-2 py-1 bg-blue-500 text-white rounded hover:bg-blue-600 disabled:opacity-50"
            title="AI 서버 재연결 시도"
          >
            {isChecking ? '연결 중...' : '재연결'}
          </button>
        )}

        {/* 모드 전환 버튼 */}
        <div className="mode-buttons flex gap-1">
          <button
            onClick={() => onModeChange('auto')}
            className={`mode-btn text-xs px-2 py-1 rounded ${
              connectionSummary.mode === 'auto' ? 
                'bg-blue-500 text-white' : 
                'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
            title="자동 모드 (네트워크 상태에 따라 자동 전환)"
          >
            자동
          </button>
          <button
            onClick={() => onModeChange('offline')}
            className={`mode-btn text-xs px-2 py-1 rounded ${
              connectionSummary.connectionMode === 'offline' ? 
                'bg-gray-500 text-white' : 
                'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
            title="오프라인 모드 (AI 기능 비활성화)"
          >
            오프라인
          </button>
          <button
            onClick={() => onModeChange('online')}
            disabled={network === 'disconnected'}
            className={`mode-btn text-xs px-2 py-1 rounded ${
              connectionSummary.connectionMode === 'online' ? 
                'bg-green-500 text-white' : 
                'bg-gray-200 text-gray-700 hover:bg-gray-300'
            } disabled:opacity-50`}
            title="온라인 모드 (AI 기능 강제 활성화)"
          >
            온라인
          </button>
        </div>
      </div>
    </div>
  );
};

export default ConnectionModeIndicator;
