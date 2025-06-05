import React, { useState, useEffect } from 'react';
import { 
  AlertTriangle, X, ChevronDown, ChevronRight, Zap, 
  Info, AlertCircle, CheckCircle, ExternalLink, Award,
  Clock, Target, Lightbulb, Wrench
} from 'lucide-react';
import './EnhancedErrorPanel.css';

const EnhancedErrorPanel = ({ 
  validation = {},
  onErrorClick, 
  onAutoFix, 
  onAutoFixAll,
  onDismiss,
  className = '' 
}) => {
  const [isExpanded, setIsExpanded] = useState(true);
  const [selectedError, setSelectedError] = useState(null);
  const [showSuggestions, setShowSuggestions] = useState(false);

  const {
    valid = true,
    errors = [],
    warnings = [],
    suggestions = [],
    syntax_score = 100,
    diagram_type = 'unknown',
    render_time = 0,
    auto_fix_available = false
  } = validation;

  const allIssues = [...errors, ...warnings];
  const totalIssues = allIssues.length;

  // 심각도별 아이콘
  const getSeverityIcon = (severity) => {
    switch (severity) {
      case 'error':
        return <AlertTriangle size={14} className="error-icon" />;
      case 'warning':
        return <AlertCircle size={14} className="warning-icon" />;
      case 'info':
        return <Info size={14} className="info-icon" />;
      case 'success':
        return <CheckCircle size={14} className="success-icon" />;
      default:
        return <Info size={14} className="hint-icon" />;
    }
  };

  // 점수에 따른 등급 및 색상
  const getScoreInfo = (score) => {
    if (score >= 95) return { grade: 'A+', color: '#22c55e', message: '완벽!' };
    if (score >= 90) return { grade: 'A', color: '#22c55e', message: '훌륭함' };
    if (score >= 80) return { grade: 'B', color: '#3b82f6', message: '양호' };
    if (score >= 70) return { grade: 'C', color: '#f59e0b', message: '보통' };
    if (score >= 60) return { grade: 'D', color: '#f97316', message: '개선 필요' };
    return { grade: 'F', color: '#ef4444', message: '많은 수정 필요' };
  };

  const scoreInfo = getScoreInfo(syntax_score);

  const handleErrorClick = (error) => {
    setSelectedError(selectedError?.id === error.id ? null : error);
    onErrorClick?.(error);
  };

  const handleAutoFixAll = () => {
    onAutoFixAll?.();
  };

  if (totalIssues === 0 && valid) {
    return (
      <div className={`enhanced-error-panel success ${className}`}>
        <div className="error-header">
          <CheckCircle size={16} className="success-icon" />
          <span className="success-title">문제 없음</span>
          
          <div className="score-badge success">
            <Award size={12} />
            <span>{scoreInfo.grade}</span>
          </div>
          
          {render_time > 0 && (
            <div className="render-time">
              <Clock size={12} />
              <span>{render_time}s</span>
            </div>
          )}
          
          {diagram_type !== 'unknown' && (
            <div className="diagram-type">
              <Target size={12} />
              <span>{diagram_type}</span>
            </div>
          )}
        </div>
        
        {suggestions.length > 0 && (
          <div className="suggestions-section">
            <button 
              className="suggestions-toggle"
              onClick={() => setShowSuggestions(!showSuggestions)}
            >
              <Lightbulb size={14} />
              <span>제안사항 {suggestions.length}개</span>
              {showSuggestions ? <ChevronDown size={14} /> : <ChevronRight size={14} />}
            </button>
            
            {showSuggestions && (
              <div className="suggestions-list">
                {suggestions.map((suggestion, index) => (
                  <div key={index} className={`suggestion-item ${suggestion.severity}`}>
                    <span className="suggestion-icon">{suggestion.icon || '💡'}</span>
                    <span className="suggestion-message">{suggestion.message}</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    );
  }

  return (
    <div className={`enhanced-error-panel ${valid ? 'warnings-only' : 'has-errors'} ${className}`}>
      <div 
        className="error-header" 
        onClick={() => setIsExpanded(!isExpanded)}
      >
        {isExpanded ? <ChevronDown size={16} /> : <ChevronRight size={16} />}
        
        <div className="header-content">
          <span className="error-title">
            문제 {totalIssues}개
            {errors.length > 0 && <span className="error-count">오류 {errors.length}</span>}
            {warnings.length > 0 && <span className="warning-count">경고 {warnings.length}</span>}
          </span>
          
          <div className="header-badges">
            <div className={`score-badge ${scoreInfo.grade.toLowerCase()}`} style={{ borderColor: scoreInfo.color }}>
              <Award size={12} />
              <span>{scoreInfo.grade}</span>
              <span className="score-number">({syntax_score})</span>
            </div>
            
            {diagram_type !== 'unknown' && (
              <div className="diagram-type">
                <Target size={12} />
                <span>{diagram_type}</span>
              </div>
            )}
            
            {render_time > 0 && (
              <div className="render-time">
                <Clock size={12} />
                <span>{render_time}s</span>
              </div>
            )}
          </div>
        </div>
        
        <div className="header-actions">
          {auto_fix_available && onAutoFixAll && (
            <button 
              className="auto-fix-all-btn"
              onClick={(e) => {
                e.stopPropagation();
                handleAutoFixAll();
              }}
              title="모든 자동 수정 적용"
            >
              <Wrench size={14} />
              <span>전체 수정</span>
            </button>
          )}
          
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
      </div>

      {isExpanded && (
        <div className="error-content">
          {/* 점수 및 상태 표시 */}
          <div className="status-summary">
            <div className="score-details">
              <div className="score-circle" style={{ background: `conic-gradient(${scoreInfo.color} ${syntax_score * 3.6}deg, #e5e7eb 0deg)` }}>
                <span className="score-text">{syntax_score}</span>
              </div>
              <div className="score-info">
                <div className="score-grade" style={{ color: scoreInfo.color }}>{scoreInfo.grade}</div>
                <div className="score-message">{scoreInfo.message}</div>
              </div>
            </div>
          </div>

          {/* 오류 목록 */}
          <div className="error-list">
            {allIssues.map((issue, index) => (
              <div key={`${issue.id}-${index}`} className="error-item-container">
                <div 
                  className={`error-item ${issue.severity} ${selectedError?.id === issue.id ? 'selected' : ''}`}
                  onClick={() => handleErrorClick(issue)}
                >
                  <div className="error-icon-container">
                    {getSeverityIcon(issue.severity)}
                  </div>
                  
                  <div className="error-content">
                    <div className="error-message">{issue.message}</div>
                    <div className="error-location">
                      줄 {issue.line}, 열 {issue.column}
                      {issue.type && (
                        <span className="error-type"> • {issue.type}</span>
                      )}
                      {issue.context && (
                        <span className="error-context"> • {issue.context}</span>
                      )}
                    </div>
                  </div>
                  
                  <div className="error-actions">
                    {issue.auto_fix?.available && onAutoFix && (
                      <button
                        className="auto-fix-btn"
                        onClick={(e) => {
                          e.stopPropagation();
                          onAutoFix(issue.id);
                        }}
                        title={issue.auto_fix.description || "자동 수정"}
                      >
                        <Zap size={12} />
                      </button>
                    )}
                  </div>
                </div>

                {selectedError?.id === issue.id && (
                  <div className="error-details">
                    {issue.suggestion && (
                      <div className="error-suggestion">
                        <strong>해결 방법:</strong> {issue.suggestion}
                      </div>
                    )}
                    
                    {issue.auto_fix?.available && (
                      <div className="auto-fix-hint">
                        <Zap size={12} />
                        <span>자동 수정 가능: {issue.auto_fix.description}</span>
                      </div>
                    )}
                    
                    {issue.details && (
                      <div className="error-additional-details">
                        <strong>상세 정보:</strong> {issue.details}
                      </div>
                    )}
                    
                    {issue.doc_url && (
                      <div className="error-docs">
                        <a 
                          href={issue.doc_url} 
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

          {/* 제안사항 */}
          {suggestions.length > 0 && (
            <div className="suggestions-section">
              <button 
                className="suggestions-toggle"
                onClick={() => setShowSuggestions(!showSuggestions)}
              >
                <Lightbulb size={14} />
                <span>개선 제안 {suggestions.length}개</span>
                {showSuggestions ? <ChevronDown size={14} /> : <ChevronRight size={14} />}
              </button>
              
              {showSuggestions && (
                <div className="suggestions-list">
                  {suggestions.map((suggestion, index) => (
                    <div key={index} className={`suggestion-item ${suggestion.severity}`}>
                      <span className="suggestion-icon">{suggestion.icon || '💡'}</span>
                      <span className="suggestion-message">{suggestion.message}</span>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default EnhancedErrorPanel;
