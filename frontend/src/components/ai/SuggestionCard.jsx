import React from 'react';

/**
 * 개별 AI 제안 카드 컴포넌트
 */
const SuggestionCard = ({
  suggestion,
  index,
  isSelected = false,
  onSelect,
  onApply,
  theme = 'light'
}) => {
  // 제안 타입별 아이콘
  const getTypeIcon = (type) => {
    const icons = {
      'structure': '🏗️',
      'naming': '🏷️',
      'readability': '👁️',
      'performance': '⚡',
      'style': '🎨',
      'documentation': '📚',
      'general': '💡'
    };
    return icons[type] || '💡';
  };

  // 우선순위별 색상
  const getPriorityColor = (priority) => {
    const colors = {
      'high': '#ef4444',
      'medium': '#f59e0b', 
      'low': '#10b981'
    };
    return colors[priority] || '#6b7280';
  };

  // 영향도 표시
  const getImpactText = (impact) => {
    const texts = {
      'high': '높음',
      'medium': '보통',
      'low': '낮음'
    };
    return texts[impact] || '보통';
  };

  // 작업량 표시
  const getEffortText = (effort) => {
    const texts = {
      'high': '많음',
      'medium': '보통',
      'low': '적음'
    };
    return texts[effort] || '보통';
  };

  return (
    <div 
      className={`suggestion-card ${theme} ${isSelected ? 'selected' : ''}`}
      onClick={onSelect}
    >
      <div className="card-header">
        <div className="suggestion-info">
          <span className="suggestion-icon">{getTypeIcon(suggestion.type)}</span>
          <span className="suggestion-number">#{index + 1}</span>
          <div 
            className="priority-badge"
            style={{ backgroundColor: getPriorityColor(suggestion.priority) }}
          >
            {suggestion.priority === 'high' ? '높음' :
             suggestion.priority === 'medium' ? '보통' : '낮음'}
          </div>
        </div>
        <button
          className="apply-btn"
          onClick={(e) => {
            e.stopPropagation();
            onApply();
          }}
          title="제안 적용"
        >
          ✅ 적용
        </button>
      </div>

      <div className="card-content">
        <h5 className="suggestion-title">{suggestion.title}</h5>
        <p className="suggestion-description">{suggestion.description}</p>
        
        <div className="suggestion-metrics">
          <div className="metric-item">
            <span className="metric-label">영향도:</span>
            <span className={`metric-value impact-${suggestion.impact}`}>
              {getImpactText(suggestion.impact)}
            </span>
          </div>
          <div className="metric-item">
            <span className="metric-label">작업량:</span>
            <span className={`metric-value effort-${suggestion.effort}`}>
              {getEffortText(suggestion.effort)}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SuggestionCard;
