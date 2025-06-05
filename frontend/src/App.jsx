import React, { useState, useEffect, useCallback } from 'react';
import Layout from './components/Layout';
import FileExplorer from './components/FileExplorer';
import CodeEditor from './components/CodeEditor';
import DiagramViewer from './components/DiagramViewer';
import AIChat from './components/ai/AIChat';
import AISuggestionPanel from './components/ai/AISuggestionPanel';  // AI 제안 패널 추가
import Header from './components/Header';
import StatusBar from './components/StatusBar';
import { useFileManager, useFileDownload } from './hooks/useFileManager';
import { useTheme } from './hooks/useTheme';
import './App.css';

function App() {
  const [plantUMLCode, setPlantUMLCode] = useState(`@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml`);
  const [isOnline, setIsOnline] = useState(navigator.onLine);
  const [validationErrors, setValidationErrors] = useState([]);
  const [showAISuggestions, setShowAISuggestions] = useState(true);  // AI 제안 패널 표시 여부

  const { appliedTheme, toggleLightDark, isTransitioning } = useTheme();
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

  useEffect(() => {
    const handleOnline = () => setIsOnline(true);
    const handleOffline = () => setIsOnline(false);
    window.addEventListener('online', handleOnline);
    window.addEventListener('offline', handleOffline);
    return () => {
      window.removeEventListener('online', handleOnline);
      window.removeEventListener('offline', handleOffline);
    };
  }, []);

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
        theme={appliedTheme} onThemeToggle={toggleLightDark} isOnline={isOnline}
        currentFile={currentFile} isDirty={isDirty} onSave={handleSave} 
        onDownload={handleDownload}
        showAISuggestions={showAISuggestions}
        onToggleAISuggestions={() => setShowAISuggestions(!showAISuggestions)}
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
            code={plantUMLCode} onChange={handleCodeChange} theme={appliedTheme}
            currentFile={currentFile} onSave={handleSave} onValidationChange={setValidationErrors}
          />
        </Layout.Main>
        
        <Layout.Sidebar>
          <div className="right-sidebar-content">
            <DiagramViewer 
              plantUMLCode={plantUMLCode} theme={appliedTheme} validationErrors={validationErrors}
              isOnline={isOnline} currentFile={currentFile}
            />
            
            {/* AI 제안 패널 */}
            {showAISuggestions && (
              <AISuggestionPanel
                currentCode={plantUMLCode}
                onCodeUpdate={handleAIPlantUMLUpdate}
                theme={appliedTheme}
                isVisible={showAISuggestions}
                className="ai-suggestions-panel"
              />
            )}
            
            <AIChat 
              currentPlantUMLCode={plantUMLCode}
              onPlantUMLUpdate={handleAIPlantUMLUpdate}
              theme={appliedTheme}
              isOnline={isOnline}
              className="ai-chat-panel"
            />
          </div>
        </Layout.Sidebar>
      </Layout>
      
      <StatusBar 
        theme={appliedTheme} isOnline={isOnline} currentFile={currentFile} isDirty={isDirty}
        validationErrors={validationErrors} fileLoading={fileLoading} fileError={fileError}
      />
    </div>
  );
}

export default App;
