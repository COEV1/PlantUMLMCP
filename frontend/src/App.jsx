import React, { useState, useEffect, useCallback } from 'react';
import Layout from './components/Layout';
import FileExplorer from './components/FileExplorer';
import CodeEditor from './components/CodeEditor';
import DiagramViewer from './components/DiagramViewer';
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
  const [showAPITest, setShowAPITest] = useState(false);

  const { appliedTheme, toggleLightDark, isTransitioning } = useTheme();

  const {
    currentFile, files, isDirty, loading: fileLoading, error: fileError,
    loadFile, saveFile, updateContent
  } = useFileManager({
    onFileChange: (file) => {
      if (file && file.content) {
        setPlantUMLCode(file.content);
      }
    },
    onError: (error) => {
      console.error('파일 관리 오류:', error);
    }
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

  // 코드 변경 핸들러
  const handleCodeChange = useCallback((newCode) => {
    setPlantUMLCode(newCode);
    updateContent(newCode);
  }, [updateContent]);

  // 파일 저장 핸들러
  const handleSave = useCallback(async () => {
    if (currentFile && isDirty) {
      const success = await saveFile(currentFile.path, plantUMLCode);
      if (success) {
        console.log('파일 저장 완료');
      }
    } else if (!currentFile) {
      const fileName = `untitled_${Date.now()}.puml`;
      const success = await saveFile(fileName, plantUMLCode);
      if (success) {
        console.log('새 파일 저장 완료');
      }
    }
  }, [currentFile, isDirty, plantUMLCode, saveFile]);

  // 파일 다운로드 핸들러
  const handleDownload = useCallback(() => {
    const fileName = currentFile?.name || `diagram_${Date.now()}.puml`;
    downloadFile(plantUMLCode, fileName, 'text/plain');
  }, [currentFile, plantUMLCode, downloadFile]);

  // 키보드 단축키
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
        onAPITest={() => setShowAPITest(true)}
      />
      
      <Layout>
        <Layout.Sidebar>
          <FileExplorer 
            currentFile={currentFile}
            onFileSelect={(file) => {
              if (file && file.content) {
                setPlantUMLCode(file.content);
              }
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
          <DiagramViewer 
            plantUMLCode={plantUMLCode}
            theme={appliedTheme}
            validationErrors={validationErrors}
            isOnline={isOnline}
            currentFile={currentFile}
          />
        </Layout.Sidebar>
      </Layout>
      
      <StatusBar 
        theme={appliedTheme}
        isOnline={isOnline}
        currentFile={currentFile}
        isDirty={isDirty}
        validationErrors={validationErrors}
        fileLoading={fileLoading}
        fileError={fileError}
      />
    </div>
  );
}

export default App;
