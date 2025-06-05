import React, { useState, useEffect, useCallback } from 'react';
import Layout from './components/Layout';
import FileExplorer from './components/FileExplorer';
import CodeEditor from './components/CodeEditor';
import DiagramViewer from './components/DiagramViewer';
import Header from './components/Header';
import StatusBar from './components/StatusBar';
import { useFileManager, useFileDownload } from './hooks/useFileManager';
import './App.css';

function App() {
  const [plantUMLCode, setPlantUMLCode] = useState(`@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml`);
  const [isOnline, setIsOnline] = useState(navigator.onLine);
  const [theme, setTheme] = useState('light');
  const [validationErrors, setValidationErrors] = useState([]);
  const [showAPITest, setShowAPITest] = useState(false);

  // 파일 관리 훅 사용
  const {
    currentFile,
    files,
    isDirty,
    loading: fileLoading,
    error: fileError,
    loadFile,
    saveFile,
    updateContent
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

  // 온라인/오프라인 상태 감지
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

  // 테마 초기화
  useEffect(() => {
    const savedTheme = localStorage.getItem('plantumlmcp-theme') || 'light';
    setTheme(savedTheme);
    document.documentElement.setAttribute('data-theme', savedTheme);
  }, []);
  // 테마 변경 핸들러
  const toggleTheme = useCallback(() => {
    const newTheme = theme === 'light' ? 'dark' : 'light';
    setTheme(newTheme);
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('plantumlmcp-theme', newTheme);
  }, [theme]);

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
      // 새 파일 저장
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
    <div className="app">
      <Header 
        theme={theme}
        onThemeToggle={toggleTheme}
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
            theme={theme}
            currentFile={currentFile}
            onSave={handleSave}
            onValidationChange={setValidationErrors}
          />
        </Layout.Main>
        
        <Layout.Sidebar>
          <DiagramViewer 
            plantUMLCode={plantUMLCode}
            theme={theme}
            validationErrors={validationErrors}
            isOnline={isOnline}
            currentFile={currentFile}
          />
        </Layout.Sidebar>
      </Layout>
      
      <StatusBar 
        theme={theme}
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
