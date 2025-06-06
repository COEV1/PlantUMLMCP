import React from 'react';
import { Monitor, Sun, Moon, Wifi, WifiOff, AlertTriangle, CheckCircle, Activity, Target, Settings, BookOpen, User } from 'lucide-react';
import ConnectionModeIndicator from './ConnectionModeIndicator';

const Header = ({ 
  theme, 
  onThemeToggle, 
  isOnline, 
  currentFile, 
  isDirty, 
  validationErrors = [],
  onToggleAPITest,
  showAISuggestions = true,
  onToggleAISuggestions,
  onToggleAISettings,
  onToggleTemplateBrowser,
  onToggleUserTemplates,
  onSave,
  onDownload,
  // 새로 추가된 연결 상태 관련 props
  connectionSummary = {},
  onModeChange,
  onForceReconnect
}) => {
  const errorCount = validationErrors.filter(e => e.severity === 'error').length;
  const warningCount = validationErrors.filter(e => e.severity === 'warning').length;

  return (
    <header className="header">
      <div className="header-left">
        <div className="logo">
          <Monitor size={24} />
          <span>PlantUMLMCP</span>
        </div>
        
        <div className="file-info">
          {currentFile && (
            <span className="current-file">
              {currentFile.name}
              {isDirty && <span className="dirty-indicator">•</span>}
            </span>
          )}
          
          {validationErrors.length > 0 && (
            <div className="validation-status">
              {errorCount > 0 && (
                <span className="error-count">
                  <AlertTriangle size={14} />
                  {errorCount}
                </span>
              )}
              {warningCount > 0 && (
                <span className="warning-count">
                  <AlertTriangle size={14} />
                  {warningCount}
                </span>
              )}
              {errorCount === 0 && warningCount === 0 && (
                <span className="success-indicator">
                  <CheckCircle size={14} />
                  OK
                </span>
              )}
            </div>
          )}
        </div>
        
        {/* 강화된 연결 상태 표시 */}
        <ConnectionModeIndicator
          connectionSummary={connectionSummary}
          onModeChange={onModeChange}
          onForceReconnect={onForceReconnect}
          theme={theme}
          className="header-connection-status"
        />
      </div>
      
      <div className="header-right">
        {/* 파일 액션 */}
        <div className="file-actions">
          <button 
            className="save-button"
            onClick={onSave}
            disabled={!isDirty}
            title="파일 저장 (Ctrl+S)"
          >
            💾
          </button>
          <button 
            className="download-button"
            onClick={onDownload}
            title="파일 다운로드"
          >
            📥
          </button>
        </div>

        {/* 템플릿 브라우저 */}
        <button 
          className="template-browser-button"
          onClick={onToggleTemplateBrowser}
          aria-label="템플릿 브라우저"
          title="템플릿 라이브러리 열기"
        >
          <BookOpen size={20} />
        </button>
        
        {/* 사용자 템플릿 관리 */}
        <button 
          className="user-templates-button"
          onClick={onToggleUserTemplates}
          aria-label="내 템플릿"
          title="내 템플릿 관리"
        >
          <User size={20} />
        </button>
        
        {/* AI 제안 패널 토글 */}
        <button 
          className={`ai-suggestions-toggle ${showAISuggestions ? 'active' : ''}`}
          onClick={onToggleAISuggestions}
          aria-label="AI 제안 패널 토글"
          title={`AI 제안 패널 ${showAISuggestions ? '숨기기' : '보이기'}`}
        >
          <Target size={20} />
        </button>
        
        {/* AI 설정 패널 */}
        <button 
          className="ai-settings-button"
          onClick={onToggleAISettings}
          aria-label="AI 설정"
          title="AI 설정 관리"
        >
          <Settings size={20} />
        </button>
        
        <button 
          className="api-test-button"
          onClick={onToggleAPITest}
          aria-label="API 연동 테스트"
          title="API 연동 상태 확인"
        >
          <Activity size={20} />
        </button>
        
        <button 
          className="theme-toggle"
          onClick={onThemeToggle}
          aria-label="테마 변경"
          title={`${theme === 'light' ? '다크' : '라이트'} 테마로 변경`}
        >
          {theme === 'light' ? <Moon size={20} /> : <Sun size={20} />}
        </button>
      </div>
    </header>
  );
};

export default Header;
