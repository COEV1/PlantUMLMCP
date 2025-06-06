import React, { useState } from 'react';

const TemplatePreview = ({ template, onClose, onSelect }) => {
  const [activeTab, setActiveTab] = useState('preview');

  const handleSelectTemplate = () => {
    if (onSelect) {
      onSelect(template);
    }
    onClose();
  };

  if (!template) return null;

  return (
    <div className="template-preview-modal">
      <div className="preview-modal-content">
        {/* 헤더 */}
        <div className="preview-header">
          <h3 className="preview-title">{template.title}</h3>
          <button className="close-btn" onClick={onClose}>
            ✕
          </button>
        </div>

        {/* 탭 메뉴 */}
        <div className="preview-tabs">
          <button 
            className={`tab-btn ${activeTab === 'preview' ? 'active' : ''}`}
            onClick={() => setActiveTab('preview')}
          >
            미리보기
          </button>
          <button 
            className={`tab-btn ${activeTab === 'code' ? 'active' : ''}`}
            onClick={() => setActiveTab('code')}
          >
            코드
          </button>
          <button 
            className={`tab-btn ${activeTab === 'info' ? 'active' : ''}`}
            onClick={() => setActiveTab('info')}
          >
            정보
          </button>
        </div>

        {/* 탭 콘텐츠 */}
        <div className="preview-content">
          {/* 미리보기 탭 */}
          {activeTab === 'preview' && (
            <div className="preview-tab-content">
              <div className="diagram-preview">
                <div className="preview-placeholder">
                  <span className="preview-icon">🎨</span>
                  <p>다이어그램 미리보기</p>
                  <small>실제 다이어그램이 여기에 표시됩니다</small>
                </div>
              </div>
            </div>
          )}

          {/* 코드 탭 */}
          {activeTab === 'code' && (
            <div className="code-tab-content">
              <div className="code-preview">
                <pre className="code-block">
                  <code>{template.code || template.content}</code>
                </pre>
              </div>
            </div>
          )}

          {/* 정보 탭 */}
          {activeTab === 'info' && (
            <div className="info-tab-content">
              <div className="template-info">
                <div className="info-item">
                  <label>제목:</label>
                  <span>{template.title}</span>
                </div>
                <div className="info-item">
                  <label>카테고리:</label>
                  <span>{template.category}</span>
                </div>
                <div className="info-item">
                  <label>설명:</label>
                  <span>{template.description}</span>
                </div>
                <div className="info-item">
                  <label>작성자:</label>
                  <span>{template.author || '익명'}</span>
                </div>
                <div className="info-item">
                  <label>생성일:</label>
                  <span>{template.createdAt ? new Date(template.createdAt).toLocaleDateString() : '알 수 없음'}</span>
                </div>
                <div className="info-item">
                  <label>태그:</label>
                  <div className="tags">
                    {template.tags && template.tags.map((tag, index) => (
                      <span key={index} className="tag">{tag}</span>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>

        {/* 액션 버튼 */}
        <div className="preview-actions">
          <button className="cancel-btn" onClick={onClose}>
            취소
          </button>
          <button className="select-btn" onClick={handleSelectTemplate}>
            이 템플릿 사용하기
          </button>
        </div>
      </div>
    </div>
  );
};

export default TemplatePreview;
