import React from 'react';
import { Users, UserCheck, Brain, Lightbulb, Zap, Clock } from 'lucide-react';

/**
 * 실시간 AI 협업 패널 컴포넌트
 */
const RealTimeCollaborationPanel = ({
  isCollaborating,
  isAnalyzing,
  suggestions = [],
  feedback,
  completions = [],
  onToggleCollaboration,
  onApplySuggestion,
  theme = 'light',
  className = ''
}) => {
  // 피드백 타입별 아이콘과 색상
  const getFeedbackIcon = (type) => {
    switch (type) {
      case 'positive': return { icon: UserCheck, color: 'text-green-500' };
      case 'warning': return { icon: Brain, color: 'text-orange-500' };
      case 'info': 
      default: return { icon: Lightbulb, color: 'text-blue-500' };
    }
  };

  const feedbackConfig = feedback ? getFeedbackIcon(feedback.type) : null;

  return (
    <div className={`realtime-collaboration-panel ${theme} ${className}`}>
      {/* 헤더 */}
      <div className="collaboration-header">
        <div className="header-info">
          <div className="title-section">
            <Users size={18} />
            <h3>실시간 AI 협업</h3>
            {isAnalyzing && (
              <div className="analyzing-indicator">
                <Brain size={14} className="animate-pulse" />
                <span>분석 중...</span>
              </div>
            )}
          </div>
          <div className="status-section">
            <span className={`status-badge ${isCollaborating ? 'active' : 'inactive'}`}>
              {isCollaborating ? '협업 중' : '비활성'}
            </span>
          </div>
        </div>
        <button
          className={`collaboration-toggle ${isCollaborating ? 'active' : ''}`}
          onClick={onToggleCollaboration}
          title={isCollaborating ? '협업 모드 끄기' : '협업 모드 켜기'}
        >
          <Zap size={16} />
        </button>
      </div>

      {/* 콘텐츠 */}
      <div className="collaboration-content">
        {!isCollaborating ? (
          <div className="inactive-state">
            <div className="inactive-icon">
              <Users size={32} />
            </div>
            <h4>실시간 AI 협업을 시작하세요</h4>
            <p>
              AI가 코드 편집 중에 실시간으로 제안과 피드백을 제공합니다.
            </p>
            <button 
              className="start-collaboration-btn"
              onClick={onToggleCollaboration}
            >
              <Zap size={16} />
              협업 시작
            </button>
          </div>
        ) : (
          <div className="active-state">
            {/* 실시간 피드백 */}
            {feedback && (
              <div className={`realtime-feedback ${feedback.type}`}>
                <div className="feedback-header">
                  {feedbackConfig && (
                    <feedbackConfig.icon size={16} className={feedbackConfig.color} />
                  )}
                  <span className="feedback-label">실시간 피드백</span>
                </div>
                <p className="feedback-message">{feedback.message}</p>
              </div>
            )}

            {/* 실시간 제안 */}
            {suggestions.length > 0 && (
              <div className="realtime-suggestions">
                <div className="suggestions-header">
                  <Lightbulb size={16} />
                  <span>실시간 제안 ({suggestions.length})</span>
                </div>
                <div className="suggestions-list">
                  {suggestions.map((suggestion, index) => (
                    <RealTimeSuggestionCard
                      key={suggestion.id}
                      suggestion={suggestion}
                      index={index}
                      onApply={() => onApplySuggestion(suggestion)}
                      theme={theme}
                    />
                  ))}
                </div>
              </div>
            )}

            {/* 자동 완성 */}
            {completions.length > 0 && (
              <div className="auto-completions">
                <div className="completions-header">
                  <Clock size={16} />
                  <span>자동 완성</span>
                </div>
                <div className="completions-list">
                  {completions.map((completion, index) => (
                    <div 
                      key={index}
                      className="completion-item"
                      onClick={() => onApplySuggestion({
                        id: `completion_${index}`,
                        action: 'append',
                        content: completion.text,
                        description: completion.description
                      })}
                    >
                      <code className="completion-text">{completion.text}</code>
                      <span className="completion-desc">{completion.description}</span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* 빈 상태 (협업 중이지만 제안 없음) */}
            {suggestions.length === 0 && completions.length === 0 && !isAnalyzing && (
              <div className="empty-collaboration">
                <Brain size={24} className="text-gray-400" />
                <p>코드를 편집하면 AI가 실시간으로 제안을 제공합니다</p>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

/**
 * 실시간 제안 카드 컴포넌트
 */
const RealTimeSuggestionCard = ({
  suggestion,
  index,
  onApply,
  theme = 'light'
}) => {
  const getTypeIcon = (type) => {
    const icons = {
      'completion': '⚡',
      'enhancement': '✨',
      'styling': '🎨',
      'realtime': '🔄',
      'general': '💡'
    };
    return icons[type] || '💡';
  };

  return (
    <div className={`realtime-suggestion-card ${theme}`}>
      <div className="card-header">
        <div className="suggestion-info">
          <span className="suggestion-icon">{getTypeIcon(suggestion.type)}</span>
          <span className="suggestion-index">#{index + 1}</span>
        </div>
        <button
          className="apply-btn-small"
          onClick={onApply}
          title="제안 적용"
        >
          ⚡
        </button>
      </div>
      <div className="card-content">
        <h5 className="suggestion-title">{suggestion.title}</h5>
        <p className="suggestion-description">{suggestion.description}</p>
      </div>
    </div>
  );
};

export default RealTimeCollaborationPanel;
