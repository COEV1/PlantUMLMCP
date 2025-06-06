/**
 * 템플릿 필터 컴포넌트
 * 템플릿 검색 및 필터링을 위한 UI
 */

import React, { useState, useEffect } from 'react';
import './TemplateFilter.css';

const TemplateFilter = ({ 
  onFilterChange, 
  initialFilters = {},
  templateStats = null 
}) => {
  const [filters, setFilters] = useState({
    query: '',
    diagram_type: '',
    category: '',
    complexity: '',
    tags: [],
    is_featured: null,
    sort_by: 'usage_count',
    sort_order: 'desc',
    ...initialFilters
  });

  const [isExpanded, setIsExpanded] = useState(false);
  const [tagInput, setTagInput] = useState('');

  // 다이어그램 타입 옵션
  const diagramTypes = [
    { value: 'sequence', label: '시퀀스', icon: '🔄' },
    { value: 'class', label: '클래스', icon: '📋' },
    { value: 'usecase', label: '유스케이스', icon: '👥' },
    { value: 'activity', label: '액티비티', icon: '⚡' },
    { value: 'component', label: '컴포넌트', icon: '🧩' },
    { value: 'state', label: '상태', icon: '🔀' },
    { value: 'object', label: '객체', icon: '📦' },
    { value: 'deployment', label: '배포', icon: '🚀' },
    { value: 'timing', label: '타이밍', icon: '⏱️' },
    { value: 'network', label: '네트워크', icon: '🌐' }
  ];

  // 카테고리 옵션
  const categories = [
    { value: 'software', label: '소프트웨어', icon: '💻' },
    { value: 'business', label: '비즈니스', icon: '🏢' },
    { value: 'system', label: '시스템', icon: '⚙️' },
    { value: 'database', label: '데이터베이스', icon: '🗄️' },
    { value: 'network', label: '네트워크', icon: '🌐' },
    { value: 'project', label: '프로젝트', icon: '📋' },
    { value: 'education', label: '교육', icon: '🎓' },
    { value: 'general', label: '일반', icon: '📄' }
  ];

  // 복잡도 옵션
  const complexities = [
    { value: 'beginner', label: '초급', color: '#22c55e' },
    { value: 'intermediate', label: '중급', color: '#f59e0b' },
    { value: 'advanced', label: '고급', color: '#ef4444' },
    { value: 'expert', label: '전문가', color: '#8b5cf6' }
  ];

  // 정렬 옵션
  const sortOptions = [
    { value: 'usage_count', label: '인기순' },
    { value: 'rating', label: '평점순' },
    { value: 'created_at', label: '최신순' },
    { value: 'title', label: '이름순' }
  ];

  // 필터 변경 시 부모 컴포넌트에 알림
  useEffect(() => {
    if (onFilterChange) {
      onFilterChange(filters);
    }
  }, [filters, onFilterChange]);

  // 필터 값 업데이트
  const updateFilter = (key, value) => {
    setFilters(prev => ({
      ...prev,
      [key]: value
    }));
  };

  // 태그 추가
  const addTag = (tag) => {
    if (tag.trim() && !filters.tags.includes(tag.trim())) {
      updateFilter('tags', [...filters.tags, tag.trim()]);
      setTagInput('');
    }
  };

  // 태그 제거
  const removeTag = (tagToRemove) => {
    updateFilter('tags', filters.tags.filter(tag => tag !== tagToRemove));
  };

  // 태그 입력 핸들러
  const handleTagInputKeyPress = (e) => {
    if (e.key === 'Enter' || e.key === ',') {
      e.preventDefault();
      addTag(tagInput);
    }
  };

  // 필터 초기화
  const resetFilters = () => {
    setFilters({
      query: '',
      diagram_type: '',
      category: '',
      complexity: '',
      tags: [],
      is_featured: null,
      sort_by: 'usage_count',
      sort_order: 'desc'
    });
    setTagInput('');
  };

  // 활성 필터 수 계산
  const getActiveFilterCount = () => {
    let count = 0;
    if (filters.query) count++;
    if (filters.diagram_type) count++;
    if (filters.category) count++;
    if (filters.complexity) count++;
    if (filters.tags.length > 0) count++;
    if (filters.is_featured !== null) count++;
    return count;
  };

  return (
    <div className="template-filter">
      {/* 기본 검색 바 */}
      <div className="filter-header">
        <div className="search-container">
          <input
            type="text"
            placeholder="템플릿 검색..."
            value={filters.query}
            onChange={(e) => updateFilter('query', e.target.value)}
            className="search-input"
          />
          <span className="search-icon">🔍</span>
        </div>
        
        <div className="filter-controls">
          <button
            className={`filter-toggle ${isExpanded ? 'active' : ''}`}
            onClick={() => setIsExpanded(!isExpanded)}
          >
            <span>필터</span>
            <span className="filter-count">
              {getActiveFilterCount() > 0 && `(${getActiveFilterCount()})`}
            </span>
            <span className={`arrow ${isExpanded ? 'up' : 'down'}`}>
              {isExpanded ? '▲' : '▼'}
            </span>
          </button>
          
          {getActiveFilterCount() > 0 && (
            <button className="reset-btn" onClick={resetFilters}>
              초기화
            </button>
          )}
        </div>
      </div>

      {/* 확장된 필터 패널 */}
      {isExpanded && (
        <div className="filter-panel">
          <div className="filter-grid">
            {/* 다이어그램 타입 */}
            <div className="filter-group">
              <label className="filter-label">다이어그램 타입</label>
              <select
                value={filters.diagram_type}
                onChange={(e) => updateFilter('diagram_type', e.target.value)}
                className="filter-select"
              >
                <option value="">전체</option>
                {diagramTypes.map(type => (
                  <option key={type.value} value={type.value}>
                    {type.icon} {type.label}
                  </option>
                ))}
              </select>
            </div>

            {/* 카테고리 */}
            <div className="filter-group">
              <label className="filter-label">카테고리</label>
              <select
                value={filters.category}
                onChange={(e) => updateFilter('category', e.target.value)}
                className="filter-select"
              >
                <option value="">전체</option>
                {categories.map(category => (
                  <option key={category.value} value={category.value}>
                    {category.icon} {category.label}
                  </option>
                ))}
              </select>
            </div>

            {/* 복잡도 */}
            <div className="filter-group">
              <label className="filter-label">복잡도</label>
              <select
                value={filters.complexity}
                onChange={(e) => updateFilter('complexity', e.target.value)}
                className="filter-select"
              >
                <option value="">전체</option>
                {complexities.map(complexity => (
                  <option key={complexity.value} value={complexity.value}>
                    {complexity.label}
                  </option>
                ))}
              </select>
            </div>

            {/* 정렬 */}
            <div className="filter-group">
              <label className="filter-label">정렬</label>
              <div className="sort-controls">
                <select
                  value={filters.sort_by}
                  onChange={(e) => updateFilter('sort_by', e.target.value)}
                  className="filter-select"
                >
                  {sortOptions.map(option => (
                    <option key={option.value} value={option.value}>
                      {option.label}
                    </option>
                  ))}
                </select>
                <button
                  className={`sort-order ${filters.sort_order}`}
                  onClick={() => updateFilter('sort_order', 
                    filters.sort_order === 'desc' ? 'asc' : 'desc')}
                  title={filters.sort_order === 'desc' ? '내림차순' : '오름차순'}
                >
                  {filters.sort_order === 'desc' ? '⬇️' : '⬆️'}
                </button>
              </div>
            </div>
          </div>

          {/* 추가 옵션 */}
          <div className="filter-options">
            <label className="filter-checkbox">
              <input
                type="checkbox"
                checked={filters.is_featured === true}
                onChange={(e) => updateFilter('is_featured', 
                  e.target.checked ? true : null)}
              />
              <span>추천 템플릿만 보기</span>
            </label>
          </div>

          {/* 태그 입력 */}
          <div className="filter-group">
            <label className="filter-label">태그</label>
            <div className="tag-input-container">
              <input
                type="text"
                placeholder="태그 입력 후 Enter..."
                value={tagInput}
                onChange={(e) => setTagInput(e.target.value)}
                onKeyPress={handleTagInputKeyPress}
                className="tag-input"
              />
              <button
                onClick={() => addTag(tagInput)}
                className="tag-add-btn"
                disabled={!tagInput.trim()}
              >
                추가
              </button>
            </div>
            
            {filters.tags.length > 0 && (
              <div className="selected-tags">
                {filters.tags.map((tag, index) => (
                  <span key={index} className="selected-tag">
                    #{tag}
                    <button
                      onClick={() => removeTag(tag)}
                      className="tag-remove"
                    >
                      ×
                    </button>
                  </span>
                ))}
              </div>
            )}
          </div>

          {/* 통계 정보 (선택적) */}
          {templateStats && (
            <div className="filter-stats">
              <div className="stats-grid">
                <div className="stat-item">
                  <span className="stat-value">{templateStats.total_templates}</span>
                  <span className="stat-label">전체 템플릿</span>
                </div>
                <div className="stat-item">
                  <span className="stat-value">{templateStats.featured_count}</span>
                  <span className="stat-label">추천 템플릿</span>
                </div>
                <div className="stat-item">
                  <span className="stat-value">{templateStats.average_rating?.toFixed(1) || '0.0'}</span>
                  <span className="stat-label">평균 평점</span>
                </div>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default TemplateFilter;
