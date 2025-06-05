import React, { useState } from 'react';
import { 
  AlertTriangle, X, ChevronDown, ChevronRight, Zap, 
  Info, AlertCircle, CheckCircle, ExternalLink
} from 'lucide-react';
import { ERROR_SEVERITY } from '../hooks/usePlantUMLValidator';
import './ErrorPanel.css';

const ErrorPanel = ({ 
  errors = [], 
  onErrorClick, 
  onAutoFix, 
  onDismiss,
  className = '' 
}) => {
  const [isExpanded, setIsExpanded] = useState(true);
  const [selectedError, setSelectedError] = useState(null);

  if (errors.length === 0) {
    return (
      <div className={`error-panel success ${className}`}>
        <div className="error-header">
          <CheckCircle size={16} className="success-icon" />
          <span>문제 없음</span>
        </div>
      </div>
    );
  }

  const errorCount = errors.filter(e => e.severity === ERROR_SEVERITY.ERROR).length;
  const warningCount = errors.filter(e => e.severity === ERROR_SEVERITY.WARNING).length;

  const getErrorIcon = (severity) => {
    switch (severity) {
      case ERROR_SEVERITY.ERROR:
        return <AlertTriangle size={14} className="error-icon" />;
      case ERROR_SEVERITY.WARNING:
        return <AlertCircle size={14} className="warning-icon" />;
      case ERROR_SEVERITY.INFO:
        return <Info size={14} className="info-icon" />;
      default:
        return <Info size={14} className="hint-icon" />;
    }
  };

  const handleErrorClick = (error) => {
    setSelectedError(selectedError?.id === error.id ? null : error);
    onErrorClick?.(error);
  };

  return (
    <div className={`error-panel ${className}`}>
      <div 
        className="error-header" 
        onClick={() => setIsExpanded(!isExpanded)}
      >
        {isExpanded ? <ChevronDown size={16} /> : <ChevronRight size={16} />}
        <span className="error-title">
          문제 {errors.length}개
          {errorCount > 0 && <span className="error-count">오류 {errorCount}</span>}
          {warningCount > 0 && <span className="warning-count">경고 {warningCount}</span>}
        </span>
        
        {onDismiss && (
          <button 
            className="dismiss-btn" 
            onClick={(e) => {
              e.stopPropagation();
              onDismiss();
            }}
            title="닫기"
          >
            <X size={14} />
          </button>
        )}
      </div>

      {isExpanded && (
        <div className="error-list">
          {errors.map((error, index) => (
            <div key={`${error.id}-${index}`} className="error-item-container">
              <div 
                className={`error-item ${error.severity} ${selectedError?.id === error.id ? 'selected' : ''}`}
                onClick={() => handleErrorClick(error)}
              >
                <div className="error-icon-container">
                  {getErrorIcon(error.severity)}
                </div>
                
                <div className="error-content">
                  <div className="error-message">{error.message}</div>
                  <div className="error-location">
                    줄 {error.line}, 열 {error.column}
                    {error.context && (
                      <span className="error-context"> • {error.context}</span>
                    )}
                  </div>
                </div>
                
                <div className="error-actions">
                  {error.autoFix && onAutoFix && (
                    <button
                      className="auto-fix-btn"
                      onClick={(e) => {
                        e.stopPropagation();
                        onAutoFix(error.id);
                      }}
                      title="자동 수정"
                    >
                      <Zap size={12} />
                    </button>
                  )}
                </div>
              </div>

              {selectedError?.id === error.id && error.suggestion && (
                <div className="error-details">
                  <div className="error-suggestion">
                    <strong>해결 방법:</strong> {error.suggestion}
                  </div>
                  
                  {error.autoFix && (
                    <div className="auto-fix-hint">
                      <Zap size={12} />
                      <span>자동 수정이 가능합니다</span>
                    </div>
                  )}
                  
                  {error.docUrl && (
                    <div className="error-docs">
                      <a 
                        href={error.docUrl} 
                        target="_blank" 
                        rel="noopener noreferrer"
                        className="doc-link"
                      >
                        <ExternalLink size={12} />
                        문서 보기
                      </a>
                    </div>
                  )}
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default ErrorPanel;
