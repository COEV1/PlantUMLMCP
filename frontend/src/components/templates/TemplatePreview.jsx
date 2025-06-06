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
                  <small>실제 구현에서는 PlantUML 렌더링 결과가 표시됩니다</small>
                </div>
              </div>
              <div className="preview-description">
                <h4>설명</h4>
                <p>{template.description}</p>
                {template.instructions && (
                  <div className="instructions">
                    <h5>사용 지침</h5>
                    <p>{template.instructions}</p>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* 코드 탭 */}
          {activeTab === 'code' && (
            <div className="code-tab-content">
              <div className="code-header">
                <h4>PlantUML 코드</h4>
                <button className="copy-btn" onClick={copyToClipboard}>
                  📋 복사
                </button>
              </div>
              <div className="code-container">
                <pre className="code-block">
                  <code>{template.plantuml_code}</code>
                </pre>
              </div>
            </div>
          )}

          {/* 정보 탭 */}
          {activeTab === 'info' && (
            <div className="info-tab-content">
              <div className="info-grid">
                <div className="info-section">
                  <h4>기본 정보</h4>
                  <div className="info-item">
                    <span className="info-label">제목:</span>
                    <span className="info-value">{template.title}</span>
                  </div>
                  <div className="info-item">
                    <span className="info-label">다이어그램 타입:</span>
                    <span className="info-value">{template.diagram_type}</span>
                  </div>
                  <div className="info-item">
                    <span className="info-label">카테고리:</span>
                    <span className="info-value">{template.category}</span>
                  </div>
                  <div className="info-item">
                    <span className="info-label">복잡도:</span>
                    <span className="info-value">{template.complexity}</span>
                  </div>
                  <div className="info-item">
                    <span className="info-label">작성자:</span>
                    <span className="info-value">{template.author}</span>
                  </div>
                </div>

                <div className="info-section">
                  <h4>통계</h4>
                  <div className="info-item">
                    <span className="info-label">평점:</span>
                    <span className="info-value">
                      ⭐ {template.rating?.toFixed(1) || '0.0'}/5.0
                    </span>
                  </div>
                  <div className="info-item">
                    <span className="info-label">사용 횟수:</span>
                    <span className="info-value">{template.usage_count || 0}회</span>
                  </div>
                  <div className="info-item">
                    <span className="info-label">생성일:</span>
                    <span className="info-value">
                      {new Date(template.created_at).toLocaleDateString()}
                    </span>
                  </div>
                  {template.is_featured && (
                    <div className="info-item">
                      <span className="info-label">추천:</span>
                      <span className="info-value featured">⭐ 추천 템플릿</span>
                    </div>
                  )}
                </div>

                {template.tags && template.tags.length > 0 && (
                  <div className="info-section tags-section">
                    <h4>태그</h4>
                    <div className="tag-list">
                      {template.tags.map((tag, index) => (
                        <span key={index} className="info-tag">
                          #{tag}
                        </span>
                      ))}
                    </div>
                  </div>
                )}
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
