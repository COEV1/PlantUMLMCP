import React from 'react';
import { 
  FileText, 
  Wifi, 
  WifiOff, 
  Clock, 
  AlertTriangle, 
  CheckCircle,
  Save
} from 'lucide-react';

const StatusBar = ({ 
  currentFile, 
  isOnline, 
  codeLength, 
  validationErrors = [], 
  isDirty, 
  lastSaved 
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

  return (
    <div className="status-bar">
      <div className="status-left">
        <div className="status-item file-info">
          <FileText size={14} />
          <span>{currentFile ? currentFile.name : 'No file selected'}</span>
          {isDirty && <span className="dirty-indicator" title="저장되지 않은 변경사항">•</span>}
        </div>
        
        <div className="status-item">
          <span>{formatFileSize(codeLength)}</span>
        </div>

        <div className="status-item validation-status">
          {errorCount > 0 && (
            <span className="error-count" title={`${errorCount}개의 오류`}>
              <AlertTriangle size={14} />
              {errorCount}
            </span>
          )}
          {warningCount > 0 && (
            <span className="warning-count" title={`${warningCount}개의 경고`}>
              <AlertTriangle size={14} />
              {warningCount}
            </span>
          )}
          {validationErrors.length === 0 && (
            <span className="success-status" title="문법 오류 없음">
              <CheckCircle size={14} />
              정상
            </span>
          )}
        </div>

        {lastSaved && (
          <div className="status-item last-saved">
            <Save size={14} />
            <span title={`마지막 저장: ${lastSaved.toLocaleString('ko-KR')}`}>
              {formatTime(lastSaved)}
            </span>
          </div>
        )}
      </div>
      
      <div className="status-right">
        <div className="status-item mode">
          <span>PlantUML</span>
        </div>

        <div className="status-item encoding">
          <span>UTF-8</span>
        </div>
        
        <div className={`status-item connection ${isOnline ? 'online' : 'offline'}`}>
          {isOnline ? <Wifi size={14} /> : <WifiOff size={14} />}
          <span>{isOnline ? 'Online' : 'Offline'}</span>
        </div>
      </div>
    </div>
  );
};

export default StatusBar;
