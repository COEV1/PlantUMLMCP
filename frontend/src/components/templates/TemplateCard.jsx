/**
 * 템플릿 카드 컴포넌트
 * 개별 템플릿을 표시하는 카드 UI
 */

import React from 'react';
import './TemplateCard.css';

const TemplateCard = ({ 
  template, 
  onSelect, 
  onPreview, 
  isSelected = false,
  showPreview = true 
}) => {
  if (!template) return null;

  const {
    id,
    title,
    description,
    diagram_type,
    category,
    complexity,
    tags = [],
    rating = 0,
    usage_count = 0,
    is_featured = false,
    author = 'system'
  } = template;

  // 복잡도 레벨 색상 매핑
  const getComplexityColor = (complexity) => {
    const colors = {
      beginner: '#22c55e',     // green
      intermediate: '#f59e0b', // amber
      advanced: '#ef4444',     // red
      expert: '#8b5cf6'        // purple
    };
    return colors[complexity] || '#6b7280'; // gray as default
  };

  // 다이어그램 타입 아이콘 매핑
  const getTypeIcon = (type) => {
    const icons = {
      sequence: '🔄',
      class: '📋',
      usecase: '👥',
      activity: '⚡',
      component: '🧩',
      state: '🔀',
      object: '📦',
      deployment: '🚀',
      timing: '⏱️',
      network: '🌐'
    };
    return icons[type] || '📄';
  };

  // 카테고리 색상 매핑
  const getCategoryColor = (category) => {
    const colors = {
      software: '#3b82f6',     // blue
      business: '#10b981',     // emerald
      system: '#f59e0b',       // amber
      database: '#8b5cf6',     // purple
      network: '#06b6d4',      // cyan
      project: '#ec4899',      // pink
      education: '#84cc16',    // lime
      general: '#6b7280'       // gray
    };
    return colors[category] || '#6b7280';
  };

  // 평점 별표 렌더링
  const renderStars = (rating) => {
    const stars = [];
    const fullStars = Math.floor(rating);
    const hasHalfStar = rating % 1 >= 0.5;

    for (let i = 0; i < 5; i++) {
      if (i < fullStars) {
        stars.push(<span key={i} className="star full">★</span>);
      } else if (i === fullStars && hasHalfStar) {
        stars.push(<span key={i} className="star half">☆</span>);
      } else {
        stars.push(<span key={i} className="star empty">☆</span>);
      }
    }
    return stars;
  };

  const handleCardClick = () => {
    if (onSelect) {
      onSelect(template);
    }
  };

  const handlePreviewClick = (e) => {
    e.stopPropagation();
    if (onPreview) {
      onPreview(template);
    }
  };

  return (
    <div 
      className={`template-card ${isSelected ? 'selected' : ''} ${complexity}`}
      onClick={handleCardClick}
    >
      {/* 헤더 */}
      <div className="template-card-header">
        <div className="template-type">
          <span className="type-icon">{getTypeIcon(diagram_type)}</span>
          <span className="type-text">{diagram_type}</span>
        </div>
        {is_featured && (
          <div className="featured-badge">
            <span>⭐</span>
          </div>
        )}
      </div>

      {/* 제목 */}
      <div className="template-title">
        {title}
      </div>

      {/* 설명 */}
      <div className="template-description">
        {description}
      </div>

      {/* 메타데이터 */}
      <div className="template-metadata">
        <div className="complexity-badge" 
             style={{ backgroundColor: getComplexityColor(complexity) }}>
          {complexity}
        </div>
        <div className="category-badge"
             style={{ backgroundColor: getCategoryColor(category) }}>
          {category}
        </div>
      </div>

      {/* 태그 */}
      {tags.length > 0 && (
        <div className="template-tags">
          {tags.slice(0, 3).map((tag, index) => (
            <span key={index} className="tag">
              #{tag}
            </span>
          ))}
          {tags.length > 3 && (
            <span className="tag-more">+{tags.length - 3}</span>
          )}
        </div>
      )}

      {/* 통계 */}
      <div className="template-stats">
        <div className="rating">
          {renderStars(rating)}
          <span className="rating-text">({rating.toFixed(1)})</span>
        </div>
        <div className="usage">
          <span className="usage-icon">👁️</span>
          <span className="usage-count">{usage_count}</span>
        </div>
      </div>

      {/* 액션 버튼 */}
      <div className="template-actions">
        {showPreview && (
          <button 
            className="preview-btn"
            onClick={handlePreviewClick}
            title="미리보기"
          >
            👁️ 미리보기
          </button>
        )}
        <button 
          className="select-btn"
          onClick={handleCardClick}
          title="템플릿 선택"
        >
          ✓ 선택
        </button>
      </div>
    </div>
  );
};

export default TemplateCard;
