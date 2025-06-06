import React, { useState, useEffect, useCallback } from 'react';
import Layout from './components/Layout';
import FileExplorer from './components/FileExplorer';
import CodeEditor from './components/CodeEditor';
import DiagramViewer from './components/DiagramViewer';
import AIChat from './components/ai/AIChat';
import AISuggestionPanel from './components/ai/AISuggestionPanel';
import AISettingsPanel from './components/ai/AISettingsPanel';
import { TemplateBrowser, UserTemplateManager } from './components/templates';
import Header from './components/Header';
import StatusBar from './components/StatusBar';
import ConnectionModeIndicator from './components/ConnectionModeIndicator';
import { AIPanelWrapper } from './components/AIFeatureWrapper';
import { useFileManager, useFileDownload } from './hooks/useFileManager';
import { useTheme } from './hooks/useTheme';
import useConnectionStatus from './hooks/useConnectionStatus';
import './App.css';
import './components/ConnectionModeIndicator.css';
import './components/AIFeatureWrapper.css';

function App() {
  const [plantUMLCode, setPlantUMLCode] = useState(`@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml`);
  const [validationErrors, setValidationErrors] = useState([]);
  const [showAISuggestions, setShowAISuggestions] = useState(true);
  const [showAISettings, setShowAISettings] = useState(false);
  const [showTemplateBrowser, setShowTemplateBrowser] = useState(false);
  const [showUserTemplates, setShowUserTemplates] = useState(false);

  const { appliedTheme, toggleLightDark, isTransitioning } = useTheme();
  
  // 강화된 연결 상태 관리
  const {
    isOnline,
    aiServerStatus,
    connectionMode,
    effectiveMode,
    isAIAvailable,
    lastConnectedTime,
    reconnectAttempts,
    isCheckingConnection,
    checkAIServerStatus,
    setManualMode,
    forceReconnect,
    getConnectionSummary
  } = useConnectionStatus();

  const {
    currentFile, isDirty, loading: fileLoading, error: fileError,
    saveFile, updateContent
  } = useFileManager({
    onFileChange: (file) => {
      if (file && file.content) setPlantUMLCode(file.content);
    },
    onError: (error) => console.error('파일 관리 오류:', error)
  });
  const { downloadFile } = useFileDownload();

  const handleCodeChange = useCallback((newCode) => {
    setPlantUMLCode(newCode);
    updateContent(newCode);
  }, [updateContent]);

  const handleAIPlantUMLUpdate = useCallback((newCode) => {
    setPlantUMLCode(newCode);
    updateContent(newCode);
  }, [updateContent]);

  const handleSave = useCallback(async () => {
    if (currentFile && isDirty) {
      const success = await saveFile(currentFile.path, plantUMLCode);
      if (success) console.log('파일 저장 완료');
    } else if (!currentFile) {
      const fileName = `untitled_${Date.now()}.puml`;
      const success = await saveFile(fileName, plantUMLCode);
      if (success) console.log('새 파일 저장 완료');
    }
  }, [currentFile, isDirty, plantUMLCode, saveFile]);

  const handleDownload = useCallback(() => {
    const fileName = currentFile?.name || `diagram_${Date.now()}.puml`;
    downloadFile(plantUMLCode, fileName, 'text/plain');
  }, [currentFile, plantUMLCode, downloadFile]);

  // 연결 모드 변경 핸들러
  const handleModeChange = useCallback((mode) => {
    setManualMode(mode);
  }, [setManualMode]);

  // 강제 재연결 핸들러
  const handleForceReconnect = useCallback(async () => {
    const success = await forceReconnect();
    if (success) {
      console.log('AI 서버 재연결 성공');
    } else {
      console.warn('AI 서버 재연결 실패');
    }
  }, [forceReconnect]);

  // 템플릿 브라우저 토글
  const handleToggleTemplateBrowser = useCallback(() => {
    setShowTemplateBrowser(!showTemplateBrowser);
  }, [showTemplateBrowser]);

  // 사용자 템플릿 관리 토글
  const handleToggleUserTemplates = useCallback(() => {
    setShowUserTemplates(!showUserTemplates);
  }, [showUserTemplates]);

  // 템플릿 선택 핸들러
  const handleTemplateSelect = useCallback((template) => {
    if (template && template.plantuml_code) {
      setPlantUMLCode(template.plantuml_code);
      updateContent(template.plantuml_code);
      setShowTemplateBrowser(false); // 템플릿 선택 후 브라우저 닫기
      console.log('템플릿 적용됨:', template.title);
    }
  }, [updateContent]);

  useEffect(() => {
    const handleKeyDown = (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === 's') {
        e.preventDefault();
        handleSave();
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [handleSave]);

  return (
    <div className={`app ${isTransitioning ? 'theme-transitioning' : ''}`}>
      <Header 
        theme={appliedTheme} 
        onThemeToggle={toggleLightDark} 
        isOnline={isOnline}
        currentFile={currentFile} 
        isDirty={isDirty} 
        onSave={handleSave} 
        onDownload={handleDownload}
        showAISuggestions={showAISuggestions}
        onToggleAISuggestions={() => setShowAISuggestions(!showAISuggestions)}
        onToggleAISettings={() => setShowAISettings(!showAISettings)}
        onToggleTemplateBrowser={handleToggleTemplateBrowser}
        onToggleUserTemplates={handleToggleUserTemplates}
        // 연결 상태 정보 추가
        connectionSummary={getConnectionSummary()}
        onModeChange={handleModeChange}
        onForceReconnect={handleForceReconnect}
      />
      
      <Layout>
        <Layout.Sidebar>
          <FileExplorer 
            currentFile={currentFile}
            onFileSelect={(file) => {
              if (file && file.content) setPlantUMLCode(file.content);
            }}
          />
        </Layout.Sidebar>
        
        <Layout.Main>
          <CodeEditor 
            code={plantUMLCode} 
            onChange={handleCodeChange} 
            theme={appliedTheme}
            currentFile={currentFile} 
            onSave={handleSave} 
            onValidationChange={setValidationErrors}
          />
        </Layout.Main>
        
        <Layout.Sidebar>
          <div className="right-sidebar-content">
            <DiagramViewer 
              plantUMLCode={plantUMLCode} 
              theme={appliedTheme} 
              validationErrors={validationErrors}
              isOnline={isOnline} 
              currentFile={currentFile}
            />
            
            {/* AI 제안 패널 - 연결 상태에 따라 조정 */}
            {showAISuggestions && (
              <AIPanelWrapper
                isAIAvailable={isAIAvailable}
                title="🎯 AI 분석 및 제안"
                showWhenOffline={true}
                theme={appliedTheme}
                className="ai-suggestions-panel"
              >
                <AISuggestionPanel
                  currentCode={plantUMLCode}
                  onCodeUpdate={handleAIPlantUMLUpdate}
                  theme={appliedTheme}
                  isVisible={showAISuggestions}
                  isAIAvailable={isAIAvailable} // AI 가용성 전달
                  className="ai-suggestions-panel"
                />
              </AIPanelWrapper>
            )}
            
            {/* AI 채팅 패널 - 연결 상태에 따라 조정 */}
            <AIPanelWrapper
              isAIAvailable={isAIAvailable}
              title="💬 AI 채팅"
              showWhenOffline={true}
              theme={appliedTheme}
              className="ai-chat-panel"
            >
              <AIChat 
                currentPlantUMLCode={plantUMLCode}
                onPlantUMLUpdate={handleAIPlantUMLUpdate}
                theme={appliedTheme}
                isOnline={isOnline}
                isAIAvailable={isAIAvailable} // AI 가용성 전달
                className="ai-chat-panel"
              />
            </AIPanelWrapper>
          </div>
        </Layout.Sidebar>
      </Layout>
      
      {/* AI 설정 패널 모달 */}
      {showAISettings && (
        <div className="modal-overlay" onClick={() => setShowAISettings(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <AISettingsPanel 
              onClose={() => setShowAISettings(false)}
              onSettingsChange={(newSettings) => {
                console.log('AI 설정 변경:', newSettings);
                // 여기서 앱 전체 상태 업데이트 가능
              }}
            />
          </div>
        </div>
      )}

      {/* 템플릿 브라우저 모달 */}
      {showTemplateBrowser && (
        <div className="modal-overlay" onClick={() => setShowTemplateBrowser(false)}>
          <div className="modal-content template-browser-modal" onClick={(e) => e.stopPropagation()}>
            <TemplateBrowser
              onTemplateSelect={handleTemplateSelect}
              isVisible={showTemplateBrowser}
              showPreview={true}
            />
            <button 
              className="modal-close-btn"
              onClick={() => setShowTemplateBrowser(false)}
              title="템플릿 브라우저 닫기"
            >
              ✕
            </button>
          </div>
        </div>
      )}

      {/* 사용자 템플릿 관리 모달 */}
      {showUserTemplates && (
        <div className="modal-overlay" onClick={() => setShowUserTemplates(false)}>
          <div className="modal-content user-templates-modal" onClick={(e) => e.stopPropagation()}>
            <UserTemplateManager
              isVisible={showUserTemplates}
              currentPlantUMLCode={plantUMLCode}
              onTemplateSelect={handleTemplateSelect}
            />
            <button 
              className="modal-close-btn"
              onClick={() => setShowUserTemplates(false)}
              title="내 템플릿 관리 닫기"
            >
              ✕
            </button>
          </div>
        </div>
      )}
      
      <StatusBar 
        theme={appliedTheme} 
        isOnline={isOnline} 
        currentFile={currentFile} 
        isDirty={isDirty}
        validationErrors={validationErrors} 
        fileLoading={fileLoading} 
        fileError={fileError}
        // 연결 상태 정보 추가
        connectionSummary={getConnectionSummary()}
        aiServerStatus={aiServerStatus}
        effectiveMode={effectiveMode}
        isAIAvailable={isAIAvailable}
      />
    </div>
  );
}

export default App;
