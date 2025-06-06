/**
 * 템플릿 생성 다이얼로그 컴포넌트
 * 현재 코드를 사용자 정의 템플릿으로 저장하는 인터페이스
 */

import React, { useState, useEffect } from 'react';
import templateAPI from '../../services/templateAPI';
import './TemplateCreationDialog.css';

const TemplateCreationDialog = ({ 
  isOpen, 
  onClose, 
  plantUMLCode, 
  onTemplateCreated,
  initialMetadata = null 
}) => {
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    diagram_type: 'sequence',
    category: 'general',
    complexity: 'intermediate',
    tags: [],
    is_public: false,
    instructions: ''
  });

  const [tagInput, setTagInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [extractedMetadata, setExtractedMetadata] = useState(null);

  // 다이어그램 타입 옵션
  const diagramTypes = [
    { value: 'sequence', label: '시퀀스 다이어그램' },
    { value: 'class', label: '클래스 다이어그램' },
    { value: 'usecase', label: '유스케이스 다이어그램' },
    { value: 'activity', label: '액티비티 다이어그램' },
    { value: 'component', label: '컴포넌트 다이어그램' },
    { value: 'state', label: '상태 다이어그램' },
    { value: 'object', label: '객체 다이어그램' },
    { value: 'deployment', label: '배포 다이어그램' }
  ];

  // 카테고리 옵션
  const categories = [
    { value: 'software', label: '소프트웨어' },
    { value: 'business', label: '비즈니스' },
    { value: 'system', label: '시스템' },
    { value: 'database', label: '데이터베이스' },
    { value: 'network', label: '네트워크' },
    { value: 'project', label: '프로젝트' },
    { value: 'education', label: '교육' },
    { value: 'general', label: '일반' }
  ];

  // 복잡도 옵션
  const complexities = [
    { value: 'beginner', label: '초급' },
    { value: 'intermediate', label: '중급' },
    { value: 'advanced', label: '고급' },
    { value: 'expert', label: '전문가' }
  ];

  // 다이얼로그가 열릴 때 메타데이터 자동 추출
  useEffect(() => {
    if (isOpen && plantUMLCode) {
      const metadata = templateAPI.extractMetadataFromCode(plantUMLCode);
      setExtractedMetadata(metadata);
      
      // 폼 데이터 초기화 (initialMetadata가 있으면 우선 사용)
      setFormData({
        title: initialMetadata?.title || metadata.title || `내 템플릿 ${new Date().toLocaleDateString()}`,
        description: initialMetadata?.description || metadata.description || '사용자가 생성한 커스텀 템플릿',
        diagram_type: initialMetadata?.diagram_type || metadata.diagram_type || 'sequence',
        category: initialMetadata?.category || 'general',
        complexity: initialMetadata?.complexity || metadata.complexity || 'intermediate',
        tags: initialMetadata?.tags || metadata.tags || [],
        is_public: initialMetadata?.is_public || false,
        instructions: initialMetadata?.instructions || ''
      });
    }
  }, [isOpen, plantUMLCode, initialMetadata]);

  // 폼 필드 변경 핸들러
  const handleFieldChange = (field, value) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }));
  };

  // 태그 추가
  const addTag = () => {
    const tag = tagInput.trim().toLowerCase();
    if (tag && !formData.tags.includes(tag)) {
      handleFieldChange('tags', [...formData.tags, tag]);
      setTagInput('');
    }
  };

  // 태그 제거
  const removeTag = (tagToRemove) => {
    handleFieldChange('tags', formData.tags.filter(tag => tag !== tagToRemove));
  };

  // 태그 입력 핸들러
  const handleTagInputKeyPress = (e) => {
    if (e.key === 'Enter' || e.key === ',') {
      e.preventDefault();
      addTag();
    }
  };

  // 템플릿 저장
  const handleSave = async () => {
    if (!formData.title.trim()) {
      setError('템플릿 제목을 입력해주세요.');
      return;
    }

    if (!formData.description.trim()) {
      setError('템플릿 설명을 입력해주세요.');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await templateAPI.createTemplateFromCode(plantUMLCode, formData);
      
      if (response.success) {
        if (onTemplateCreated) {
          onTemplateCreated(response.template);
        }
        onClose();
        // 성공 메시지 (실제 구현에서는 toast 등 사용)
        alert('템플릿이 성공적으로 저장되었습니다!');
      } else {
        throw new Error(response.message || '템플릿 저장에 실패했습니다.');
      }
    } catch (err) {
      console.error('Template creation error:', err);
      setError(err.message || '템플릿 저장 중 오류가 발생했습니다.');
    } finally {
      setLoading(false);
    }
  };

  // 다이얼로그가 닫혀있으면 렌더링하지 않음
  if (!isOpen) return null;

  return (
    <div className="template-creation-backdrop" onClick={onClose}>
      <div className="template-creation-dialog" onClick={(e) => e.stopPropagation()}>
        {/* 헤더 */}
        <div className="dialog-header">
          <h2>템플릿 저장하기</h2>
          <button className="close-btn" onClick={onClose}>
            ✕
          </button>
        </div>

        {/* 콘텐츠 */}
        <div className="dialog-content">
          {/* 자동 추출된 정보 표시 */}
          {extractedMetadata && (
            <div className="extracted-info">
              <h4>자동 감지된 정보</h4>
              <div className="extracted-details">
                <span className="detail-item">
                  타입: <strong>{extractedMetadata.diagram_type}</strong>
                </span>
                <span className="detail-item">
                  복잡도: <strong>{extractedMetadata.complexity}</strong>
                </span>
                <span className="detail-item">
                  라인 수: <strong>{plantUMLCode?.split('\n').length || 0}</strong>
                </span>
              </div>
            </div>
          )}

          {/* 오류 메시지 */}
          {error && (
            <div className="error-message">
              <span className="error-icon">⚠️</span>
              {error}
            </div>
          )}

          {/* 폼 */}
          <div className="form-grid">
            {/* 제목 */}
            <div className="form-group full-width">
              <label className="form-label">제목 *</label>
              <input
                type="text"
                value={formData.title}
                onChange={(e) => handleFieldChange('title', e.target.value)}
                placeholder="템플릿 제목을 입력하세요"
                className="form-input"
                maxLength={100}
              />
            </div>

            {/* 설명 */}
            <div className="form-group full-width">
              <label className="form-label">설명 *</label>
              <textarea
                value={formData.description}
                onChange={(e) => handleFieldChange('description', e.target.value)}
                placeholder="템플릿에 대한 설명을 입력하세요"
                className="form-textarea"
                maxLength={500}
                rows={3}
              />
            </div>

            {/* 다이어그램 타입 */}
            <div className="form-group">
              <label className="form-label">다이어그램 타입</label>
              <select
                value={formData.diagram_type}
                onChange={(e) => handleFieldChange('diagram_type', e.target.value)}
                className="form-select"
              >
                {diagramTypes.map(type => (
                  <option key={type.value} value={type.value}>
                    {type.label}
                  </option>
                ))}
              </select>
            </div>

            {/* 카테고리 */}
            <div className="form-group">
              <label className="form-label">카테고리</label>
              <select
                value={formData.category}
                onChange={(e) => handleFieldChange('category', e.target.value)}
                className="form-select"
              >
                {categories.map(category => (
                  <option key={category.value} value={category.value}>
                    {category.label}
                  </option>
                ))}
              </select>
            </div>

            {/* 복잡도 */}
            <div className="form-group">
              <label className="form-label">복잡도</label>
              <select
                value={formData.complexity}
                onChange={(e) => handleFieldChange('complexity', e.target.value)}
                className="form-select"
              >
                {complexities.map(complexity => (
                  <option key={complexity.value} value={complexity.value}>
                    {complexity.label}
                  </option>
                ))}
              </select>
            </div>

            {/* 공개 설정 */}
            <div className="form-group">
              <label className="form-checkbox">
                <input
                  type="checkbox"
                  checked={formData.is_public}
                  onChange={(e) => handleFieldChange('is_public', e.target.checked)}
                />
                <span>공개 템플릿으로 저장</span>
              </label>
            </div>

            {/* 태그 */}
            <div className="form-group full-width">
              <label className="form-label">태그</label>
              <div className="tag-input-container">
                <input
                  type="text"
                  value={tagInput}
                  onChange={(e) => setTagInput(e.target.value)}
                  onKeyPress={handleTagInputKeyPress}
                  placeholder="태그 입력 후 Enter..."
                  className="tag-input"
                />
                <button
                  type="button"
                  onClick={addTag}
                  disabled={!tagInput.trim()}
                  className="tag-add-btn"
                >
                  추가
                </button>
              </div>
              
              {formData.tags.length > 0 && (
                <div className="selected-tags">
                  {formData.tags.map((tag, index) => (
                    <span key={index} className="selected-tag">
                      #{tag}
                      <button
                        type="button"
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

            {/* 사용 지침 */}
            <div className="form-group full-width">
              <label className="form-label">사용 지침 (선택)</label>
              <textarea
                value={formData.instructions}
                onChange={(e) => handleFieldChange('instructions', e.target.value)}
                placeholder="이 템플릿 사용 시 참고사항이나 주의사항을 입력하세요"
                className="form-textarea"
                rows={2}
              />
            </div>
          </div>
        </div>

        {/* 액션 버튼 */}
        <div className="dialog-actions">
          <button 
            className="cancel-btn" 
            onClick={onClose}
            disabled={loading}
          >
            취소
          </button>
          <button 
            className="save-btn" 
            onClick={handleSave}
            disabled={loading || !formData.title.trim() || !formData.description.trim()}
          >
            {loading ? '저장 중...' : '템플릿 저장'}
          </button>
        </div>
      </div>
    </div>
  );
};

export default TemplateCreationDialog;
