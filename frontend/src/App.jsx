import React, { useState, useEffect, useCallback } from 'react';
import Layout from './components/Layout';
import FileExplorer from './components/FileExplorer';
import CodeEditor from './components/CodeEditor';
import DiagramViewer from './components/DiagramViewer';
import Header from './components/Header';
import StatusBar from './components/StatusBar';
import APIConnectionTest from './components/APIConnectionTest';
import './App.css';

function App() {
  const [currentFile, setCurrentFile] = useState(null);
  const [plantUMLCode, setPlantUMLCode] = useState(`@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml`);
  const [isOnline, setIsOnline] = useState(navigator.onLine);
  const [theme, setTheme] = useState('light');
  const [isDirty, setIsDirty] = useState(false);
  const [lastSaved, setLastSaved] = useState(null);
  const [validationErrors, setValidationErrors] = useState([]);
  const [showAPITest, setShowAPITest] = useState(false);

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

  // PlantUML 코드 변경 핸들러
  const handleCodeChange = useCallback((newCode) => {
    setPlantUMLCode(newCode);
    setIsDirty(true);
    
    // 현재 파일이 있다면 내용 업데이트
    if (currentFile) {
      setCurrentFile(prev => ({
        ...prev,
        content: newCode
      }));
    }
  }, [currentFile]);

  // 파일 선택 핸들러
  const handleFileSelect = useCallback((file) => {
    setCurrentFile(file);
    if (file && file.content !== undefined) {
      setPlantUMLCode(file.content);
      setIsDirty(false);
    }
  }, []);  // 파일 저장 핸들러
  const handleFileSave = useCallback(async (code) => {
    try {
      if (currentFile) {
        console.log('파일 저장:', currentFile.name, code);
        setIsDirty(false);
        setLastSaved(new Date());
      } else {
        const fileName = prompt('파일 이름을 입력하세요:', 'new-diagram.puml');
        if (fileName) {
          const newFile = {
            id: `file-${Date.now()}`,
            name: fileName,
            type: 'file',
            content: code,
            path: `/${fileName}`
          };
          setCurrentFile(newFile);
          setIsDirty(false);
          setLastSaved(new Date());
          console.log('새 파일 저장:', newFile);
        }
      }
    } catch (error) {
      console.error('파일 저장 실패:', error);
      alert('파일 저장에 실패했습니다.');
    }
  }, [currentFile]);

  // 검증 오류 핸들러
  const handleValidationChange = useCallback((errors) => {
    setValidationErrors(errors);
  }, []);

  // 새 파일 생성 핸들러
  const handleFileCreate = useCallback((file) => {
    setCurrentFile(file);
    setPlantUMLCode(file.content);
    setIsDirty(false);
  }, []);

  // 파일 삭제 핸들러
  const handleFileDelete = useCallback((file) => {
    if (currentFile && currentFile.id === file.id) {
      setCurrentFile(null);
      setPlantUMLCode(`@startuml
!theme plain
title New Diagram

' 여기에 다이어그램을 작성하세요

@enduml`);
      setIsDirty(false);
    }
  }, [currentFile]);

  return (
    <div className={`app ${theme}`}>
      <Header 
        theme={theme}
        onThemeToggle={toggleTheme}
        isOnline={isOnline}
        currentFile={currentFile}
        isDirty={isDirty}
        validationErrors={validationErrors}
        onToggleAPITest={() => setShowAPITest(!showAPITest)}
      />
      
      {showAPITest && (
        <div className="api-test-overlay">
          <APIConnectionTest />
        </div>
      )}
      
      <div className="app-content">
        <Layout
          leftPanel={
            <FileExplorer 
              onFileSelect={handleFileSelect}
              currentFile={currentFile}
              onFileCreate={handleFileCreate}
              onFileDelete={handleFileDelete}
            />
          }
          centerPanel={
            <CodeEditor
              code={plantUMLCode}
              onChange={handleCodeChange}
              theme={theme}
              currentFile={currentFile}
              onSave={handleFileSave}
              onValidationChange={handleValidationChange}
              isReadOnly={false}
            />
          }
          rightPanel={
            <DiagramViewer
              plantUMLCode={plantUMLCode}
              theme={theme}
              validationErrors={validationErrors}
              isOnline={isOnline}
            />
          }
          defaultSizes={{ left: 22, center: 48, right: 30 }}
          minSizes={{ left: 15, center: 35, right: 20 }}
          maxSizes={{ left: 35, center: 65, right: 50 }}
        />
      </div>
      
      <StatusBar 
        currentFile={currentFile}
        isOnline={isOnline}
        codeLength={plantUMLCode.length}
        validationErrors={validationErrors}
        isDirty={isDirty}
        lastSaved={lastSaved}
      />
    </div>
  );
}

export default App;