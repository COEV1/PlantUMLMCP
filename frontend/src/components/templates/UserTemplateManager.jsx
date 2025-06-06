/**
 * 사용자 템플릿 관리 컴포넌트
 * 사용자가 생성한 템플릿들을 관리하는 인터페이스
 */

import React, { useState, useEffect, useCallback } from 'react';
import TemplateCard from './TemplateCard';
import TemplateCreationDialog from './TemplateCreationDialog';
import templateAPI from '../../services/templateAPI';
import './UserTemplateManager.css';

const UserTemplateManager = ({ 
  isVisible = true,
  currentPlantUMLCode = '',
  onTemplateSelect 
}) => {
  const [userTemplates, setUserTemplates] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [showCreationDialog, setShowCreationDialog] = useState(false);
  const [editingTemplate, setEditingTemplate] = useState(null);
  const [selectedTemplate, setSelectedTemplate] = useState(null);

  // 사용자 템플릿 목록 로드
  const loadUserTemplates = useCallback(async () => {
    try {
      setLoading(true);
      setError(null);

      const response = await templateAPI.getUserTemplates({
        limit: 50,
        sort_by: 'updated_at',
        sort_order: 'desc'
      });

      if (response.success) {
        setUserTemplates(response.templates || []);
      } else {
        throw new Error(response.message || '사용자 템플릿을 불러오는데 실패했습니다.');
      }
    } catch (err) {
      console.error('Failed to load user templates:', err);
      setError(err.message || '템플릿을 불러오는 중 오류가 발생했습니다.');
    } finally {
      setLoading(false);
    }
  }, []);

  // 컴포넌트 마운트 시 템플릿 로드
  useEffect(() => {
    if (isVisible) {
      loadUserTemplates();
    }
  }, [isVisible, loadUserTemplates]);

  // 새 템플릿 생성
  const handleCreateNewTemplate = () => {
    if (!currentPlantUMLCode?.trim()) {
      alert('저장할 PlantUML 코드가 없습니다. 먼저 다이어그램을 작성해주세요.');
      return;
    }
    setEditingTemplate(null);
    setShowCreationDialog(true);
  };

  // 템플릿 편집
  const handleEditTemplate = (template) => {
    setEditingTemplate(template);
    setShowCreationDialog(true);
  };

  // 템플릿 삭제
  const handleDeleteTemplate = async (template) => {
    if (!window.confirm(`'${template.title}' 템플릿을 삭제하시겠습니까?`)) {
      return;
    }

    try {
      setLoading(true);
      const response = await templateAPI.deleteTemplate(template.id);
      
      if (response.success) {
        setUserTemplates(prev => prev.filter(t => t.id !== template.id));
        alert('템플릿이 삭제되었습니다.');
      } else {
        throw new Error(response.message || '템플릿 삭제에 실패했습니다.');
      }
    } catch (err) {
      console.error('Failed to delete template:', err);
      alert(err.message || '템플릿 삭제 중 오류가 발생했습니다.');
    } finally {
      setLoading(false);
    }
  };

  // 템플릿 복제
  const handleDuplicateTemplate = async (template) => {
    try {
      setLoading(true);
      const response = await templateAPI.duplicateTemplate(template.id, {
        title: `${template.title} (복사본)`
      });
      
      if (response.success) {
        setUserTemplates(prev => [response.template, ...prev]);
        alert('템플릿이 복제되었습니다.');
      } else {
        throw new Error(response.message || '템플릿 복제에 실패했습니다.');
      }
    } catch (err) {
      console.error('Failed to duplicate template:', err);
      alert(err.message || '템플릿 복제 중 오류가 발생했습니다.');
    } finally {
      setLoading(false);
    }
  };

  // 템플릿 선택
  const handleTemplateSelect = (template) => {
    setSelectedTemplate(template);
    if (onTemplateSelect) {
      onTemplateSelect(template);
    }
  };

  // 템플릿 생성/수정 완료
  const handleTemplateCreated = (newTemplate) => {
    if (editingTemplate) {
      // 수정된 경우
      setUserTemplates(prev => 
        prev.map(t => t.id === newTemplate.id ? newTemplate : t)
      );
    } else {
      // 새로 생성된 경우
      setUserTemplates(prev => [newTemplate, ...prev]);
    }
    setEditingTemplate(null);
  };

  if (!isVisible) {
    return null;
  }

  return (
    <div className="user-template-manager">
      {/* 헤더 */}
      <div className="manager-header">
        <div className="header-content">
          <h2 className="manager-title">
            <span className="title-icon">👤</span>
            내 템플릿
          </h2>
          <div className="header-stats">
            <span className="template-count">
              {userTemplates.length}개 템플릿
            </span>
          </div>
        </div>
        
        <button 
          className="create-template-btn"
          onClick={handleCreateNewTemplate}
          disabled={!currentPlantUMLCode?.trim()}
          title={!currentPlantUMLCode?.trim() ? '먼저 다이어그램을 작성해주세요' : '현재 다이어그램을 템플릿으로 저장'}
        >
          <span className="btn-icon">➕</span>
          새 템플릿 만들기
        </button>
      </div>

      {/* 콘텐츠 */}
      <div className="manager-content">
        {/* 로딩 상태 */}
        {loading && userTemplates.length === 0 && (
          <div className="loading-state">
            <div className="loading-spinner"></div>
            <p>템플릿을 불러오는 중...</p>
          </div>
        )}

        {/* 오류 상태 */}
        {error && (
          <div className="error-state">
            <span className="error-icon">⚠️</span>
            <p>{error}</p>
            <button onClick={loadUserTemplates} className="retry-btn">
              다시 시도
            </button>
          </div>
        )}

        {/* 빈 상태 */}
        {!loading && !error && userTemplates.length === 0 && (
          <div className="empty-state">
            <span className="empty-icon">📝</span>
            <h3>아직 생성된 템플릿이 없습니다</h3>
            <p>현재 작업 중인 다이어그램을 템플릿으로 저장해보세요.</p>
            <button 
              className="create-first-template-btn"
              onClick={handleCreateNewTemplate}
              disabled={!currentPlantUMLCode?.trim()}
            >
              첫 번째 템플릿 만들기
            </button>
          </div>
        )}

        {/* 템플릿 그리드 */}
        {userTemplates.length > 0 && (
          <div className="user-templates-grid">
            {userTemplates.map((template) => (
              <div key={template.id} className="user-template-item">
                <TemplateCard
                  template={template}
                  onSelect={handleTemplateSelect}
                  isSelected={selectedTemplate?.id === template.id}
                  showPreview={false}
                />
                
                {/* 사용자 템플릿 전용 액션 버튼 */}
                <div className="template-actions">
                  <button
                    className="action-btn edit-btn"
                    onClick={() => handleEditTemplate(template)}
                    title="템플릿 편집"
                  >
                    ✏️ 편집
                  </button>
                  <button
                    className="action-btn duplicate-btn"
                    onClick={() => handleDuplicateTemplate(template)}
                    title="템플릿 복제"
                  >
                    📋 복제
                  </button>
                  <button
                    className="action-btn delete-btn"
                    onClick={() => handleDeleteTemplate(template)}
                    title="템플릿 삭제"
                  >
                    🗑️ 삭제
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}

        {/* 하단 로딩 */}
        {loading && userTemplates.length > 0 && (
          <div className="loading-more">
            <div className="loading-spinner small"></div>
            <span>처리 중...</span>
          </div>
        )}
      </div>

      {/* 템플릿 생성/편집 다이얼로그 */}
      <TemplateCreationDialog
        isOpen={showCreationDialog}
        onClose={() => {
          setShowCreationDialog(false);
          setEditingTemplate(null);
        }}
        plantUMLCode={currentPlantUMLCode}
        onTemplateCreated={handleTemplateCreated}
        initialMetadata={editingTemplate ? {
          title: editingTemplate.title,
          description: editingTemplate.description,
          diagram_type: editingTemplate.diagram_type,
          category: editingTemplate.category,
          complexity: editingTemplate.complexity,
          tags: editingTemplate.tags || [],
          is_public: editingTemplate.is_public,
          instructions: editingTemplate.instructions || ''
        } : null}
      />
    </div>
  );
};

export default UserTemplateManager;
