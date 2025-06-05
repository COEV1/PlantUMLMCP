import React from 'react';
import { 
  FileText, 
  Wifi, 
  WifiOff, 
  Clock, 
  AlertTriangle, 
  CheckCircle,
  Save,
  Zap,
  ZapOff,
  RotateCcw
} from 'lucide-react';

const StatusBar = ({ 
  theme = 'light',
  currentFile, 
  isOnline, 
  codeLength, 
  validationErrors = [], 
  isDirty, 
  lastSaved,
  fileLoading,
  fileError,
  // 새로 추가된 연결 상태 관련 props
  connectionSummary = {},
  aiServerStatus = 'unknown',
  effectiveMode = 'offline',
  isAIAvailable = false
}) => {
  const formatFileSize = (length) => {
    if (length < 1024) return `${length} bytes`;
    if (length < 1024 * 1024) return `${(length / 1024).toFixed(1)} KB`;
    return `${(length / (1024 * 1024)).toFixed(1)} MB`;
  };

  const formatTime = (date) => {
    if (!date) return null;
    return date.toLocaleTimeString('ko-KR', { 
      hour: '2-digit', 
      minute: '2-digit',
      second: '2-digit'
    });
  };

  const errorCount = validationErrors.filter(e => e.severity === 'error').length;
  const warningCount = validationErrors.filter(e => e.severity === 'warning').length;

  // 연결 상태 아이콘
  const getConnectionIcon = () => {
    if (connectionSummary.isChecking) {
      return <RotateCcw size={14} className="animate-spin" />;
    }
    if (!isOnline) {
      return <WifiOff size={14} />;
    }
    if (isAIAvailable) {
      return <Zap size={14} className="text-green-500" />;
    }
    return <ZapOff size={14} className="text-orange-500" />;
  };

  // 연결 상태 텍스트
  const getConnectionText = () => {
    if (connectionSummary.isChecking) {
      return '연결 확인 중...';
    }
    if (!isOnline) {
      return '오프라인';
    }
    if (isAIAvailable) {
      return 'AI 사용 가능';
    }
    if (aiServerStatus === 'disconnected') {
      return 'AI 서버 연결 안됨';
    }
    return '제한된 기능';
  };

  // 연결 상태 색상
  const getConnectionColor = () => {
    if (connectionSummary.isChecking) return 'text-yellow-500';
    if (!isOnline) return 'text-gray-500';
    if (isAIAvailable) return 'text-green-500';
    return 'text-orange-500';
  };

  return (
    <div className={`status-bar ${theme}`}>
      <div className="status-left">
        {/* 파일 정보 */}
        <div className="file-status">
          <FileText size={14} />
          <span>{currentFile?.name || '새 파일'}</span>
          {isDirty && (
            <span className="dirty-indicator" title="저장되지 않은 변경사항">
              •
            </span>
          )}
          {codeLength && (
            <span className="file-size">
              ({formatFileSize(codeLength)})
            </span>
          )}
        </div>

        {/* 로딩 상태 */}
        {fileLoading && (
          <div className="loading-status">
            <RotateCcw size={14} className="animate-spin" />
            <span>로딩 중...</span>
          </div>
        )}

        {/* 파일 오류 */}
        {fileError && (
          <div className="error-status">
            <AlertTriangle size={14} className="text-red-500" />
            <span className="text-red-500">파일 오류</span>
          </div>
        )}

        {/* 검증 상태 */}
        <div className="validation-status">
          {errorCount > 0 && (
            <span className="error-indicator">
              <AlertTriangle size={14} className="text-red-500" />
              <span className="text-red-500">{errorCount} 오류</span>
            </span>
          )}
          {warningCount > 0 && (
            <span className="warning-indicator">
              <AlertTriangle size={14} className="text-orange-500" />
              <span className="text-orange-500">{warningCount} 경고</span>
            </span>
          )}
          {errorCount === 0 && warningCount === 0 && validationErrors.length === 0 && (
            <span className="success-indicator">
              <CheckCircle size={14} className="text-green-500" />
              <span className="text-green-500">문법 정상</span>
            </span>
          )}
        </div>
      </div>

      <div className="status-right">
        {/* 마지막 저장 시간 */}
        {lastSaved && (
          <div className="save-status">
            <Save size={14} />
            <span>저장: {formatTime(lastSaved)}</span>
          </div>
        )}

        {/* 재연결 시도 정보 */}
        {connectionSummary.reconnectAttempts > 0 && (
          <div className="reconnect-status">
            <span className="text-orange-600">
              재연결 시도: {connectionSummary.reconnectAttempts}/5
            </span>
          </div>
        )}

        {/* 마지막 AI 연결 시간 */}
        {connectionSummary.lastConnected && !isAIAvailable && (
          <div className="last-connected">
            <Clock size={14} />
            <span className="text-gray-500">
              마지막 AI 연결: {formatTime(connectionSummary.lastConnected)}
            </span>
          </div>
        )}

        {/* 연결 상태 */}
        <div className={`connection-status ${getConnectionColor()}`}>
          {getConnectionIcon()}
          <span>{getConnectionText()}</span>
        </div>

        {/* 현재 모드 표시 */}
        <div className="mode-indicator">
          <span className={`mode-badge ${effectiveMode}`}>
            {effectiveMode === 'online' ? '온라인' : '오프라인'}
          </span>
        </div>
      </div>
    </div>
  );
};

export default StatusBar;
