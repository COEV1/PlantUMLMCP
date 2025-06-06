/**
 * 템플릿 브라우저 메인 컴포넌트
 * 템플릿 검색, 필터링, 미리보기, 선택 기능을 제공
 */

import React, { useState, useEffect, useCallback } from 'react';
import TemplateCard from './TemplateCard';
import TemplateFilter from './TemplateFilter';
import TemplatePreview from './TemplatePreview';
import templateAPI from '../../services/templateAPI';
import './TemplateBrowser.css';

const TemplateBrowser = ({ 
  onTemplateSelect, 
  isVisible = true,
  initialFilters = {},
  showPreview = true 
}) => {
  const [templates, setTemplates] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [selectedTemplate, setSelectedTemplate] = useState(null);
  const [previewTemplate, setPreviewTemplate] = useState(null);
  const [templateStats, setTemplateStats] = useState(null);
  const [pagination, setPagination] = useState({
    total: 0,
    offset: 0,
    limit: 20,
    hasMore: false
  });

  // 현재 필터 상태
  const [currentFilters, setCurrentFilters] = useState({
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

  // 템플릿 검색 함수
  const searchTemplates = useCallback(async (filters = currentFilters, append = false) => {
    try {
      setLoading(true);
      setError(null);

      const searchParams = {
        ...filters,
        limit: pagination.limit,
        offset: append ? pagination.offset : 0
      };

      const response = await templateAPI.searchTemplates(searchParams);
      
      if (response.success) {
        const newTemplates = response.templates || [];
        
        setTemplates(prev => append ? [...prev, ...newTemplates] : newTemplates);
        setPagination({
          total: response.total || 0,
          offset: append ? pagination.offset + newTemplates.length : newTemplates.length,
          limit: pagination.limit,
          hasMore: (append ? pagination.offset + newTemplates.length : newTemplates.length) < (response.total || 0)
        });
      } else {
        throw new Error(response.message || '템플릿 검색에 실패했습니다.');
      }
    } catch (err) {
      console.error('Template search error:', err);
      setError(err.message || '템플릿을 불러오는 중 오류가 발생했습니다.');
      if (!append) {
        setTemplates([]);
      }
    } finally {
      setLoading(false);
    }
  }, [currentFilters, pagination.limit, pagination.offset]);

  // 템플릿 통계 정보 로드
  const loadTemplateStats = useCallback(async () => {
    try {
      const response = await templateAPI.getTemplateStats();
      if (response.success) {
        setTemplateStats(response.data);
      }
    } catch (err) {
      console.error('Failed to load template stats:', err);
    }
  }, []);

  // 초기 데이터 로드
  useEffect(() => {
    if (isVisible) {
      searchTemplates(currentFilters, false);
      loadTemplateStats();
    }
  }, [isVisible, currentFilters, searchTemplates, loadTemplateStats]);

  // 필터 변경 핸들러
  const handleFilterChange = useCallback((newFilters) => {
    setCurrentFilters(newFilters);
    setPagination(prev => ({ ...prev, offset: 0 }));
  }, []);

  // 템플릿 선택 핸들러
  const handleTemplateSelect = useCallback((template) => {
    setSelectedTemplate(template);
    if (onTemplateSelect) {
      onTemplateSelect(template);
    }
  }, [onTemplateSelect]);

  // 템플릿 미리보기 핸들러
  const handleTemplatePreview = useCallback((template) => {
    setPreviewTemplate(template);
  }, []);

  // 더 많은 템플릿 로드 (무한 스크롤)
  const loadMoreTemplates = useCallback(() => {
    if (!loading && pagination.hasMore) {
      searchTemplates(currentFilters, true);
    }
  }, [loading, pagination.hasMore, currentFilters, searchTemplates]);

  // 스크롤 이벤트 핸들러
  useEffect(() => {
    const handleScroll = () => {
      const { scrollTop, scrollHeight, clientHeight } = document.documentElement;
      
      if (scrollTop + clientHeight >= scrollHeight - 1000 && pagination.hasMore && !loading) {
        loadMoreTemplates();
      }
    };

    if (isVisible) {
      window.addEventListener('scroll', handleScroll);
      return () => window.removeEventListener('scroll', handleScroll);
    }
  }, [isVisible, pagination.hasMore, loading, loadMoreTemplates]);

  if (!isVisible) {
    return null;
  }

  return (
    <div className="template-browser">
      {/* 헤더 */}
      <div className="browser-header">
        <h2 className="browser-title">
          <span className="title-icon">📚</span>
          템플릿 라이브러리
        </h2>
        <div className="browser-stats">
          {templateStats && (
            <span className="stats-summary">
              총 {templateStats.total_templates}개 템플릿
              {templateStats.featured_count > 0 && (
                <span className="featured-info">
                  • 추천 {templateStats.featured_count}개
                </span>
              )}
            </span>
          )}
        </div>
      </div>

      {/* 필터 */}
      <TemplateFilter
        onFilterChange={handleFilterChange}
        initialFilters={currentFilters}
        templateStats={templateStats}
      />

      {/* 결과 영역 */}
      <div className="browser-content">
        {/* 로딩 상태 */}
        {loading && templates.length === 0 && (
          <div className="loading-state">
            <div className="loading-spinner"></div>
            <p>템플릿을 불러오는 중...</p>
          </div>
        )}

        {/* 오류 상태 */}
        {error && templates.length === 0 && (
          <div className="error-state">
            <span className="error-icon">⚠️</span>
            <p>{error}</p>
            <button 
              onClick={() => searchTemplates(currentFilters, false)}
              className="retry-btn"
            >
              다시 시도
            </button>
          </div>
        )}

        {/* 검색 결과 없음 */}
        {!loading && !error && templates.length === 0 && (
          <div className="empty-state">
            <span className="empty-icon">🔍</span>
            <h3>검색 결과가 없습니다</h3>
            <p>다른 키워드나 필터를 사용해보세요.</p>
          </div>
        )}

        {/* 템플릿 그리드 */}
        {templates.length > 0 && (
          <>
            <div className="results-header">
              <span className="results-count">
                {pagination.total}개 템플릿 중 {templates.length}개 표시
              </span>
              {selectedTemplate && (
                <span className="selected-info">
                  선택됨: {selectedTemplate.title}
                </span>
              )}
            </div>

            <div className="template-grid">
              {templates.map((template) => (
                <TemplateCard
                  key={template.id}
                  template={template}
                  onSelect={handleTemplateSelect}
                  onPreview={showPreview ? handleTemplatePreview : undefined}
                  isSelected={selectedTemplate?.id === template.id}
                  showPreview={showPreview}
                />
              ))}
            </div>

            {/* 더 보기 버튼 */}
            {pagination.hasMore && (
              <div className="load-more-container">
                <button
                  onClick={loadMoreTemplates}
                  disabled={loading}
                  className="load-more-btn"
                >
                  {loading ? '로딩 중...' : '더 많은 템플릿 보기'}
                </button>
              </div>
            )}

            {/* 하단 로딩 */}
            {loading && templates.length > 0 && (
              <div className="loading-more">
                <div className="loading-spinner small"></div>
                <span>더 많은 템플릿을 불러오는 중...</span>
              </div>
            )}
          </>
        )}
      </div>

      {/* 템플릿 미리보기 모달 */}
      {showPreview && previewTemplate && (
        <TemplatePreview
          template={previewTemplate}
          onClose={() => setPreviewTemplate(null)}
          onSelect={handleTemplateSelect}
        />
      )}
    </div>
  );
};

export default TemplateBrowser;
