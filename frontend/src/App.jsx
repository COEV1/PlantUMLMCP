import React, { useState, useEffect } from 'react';
import Layout from './components/Layout';
import FileExplorer from './components/FileExplorer';
import CodeEditor from './components/CodeEditor';
import DiagramViewer from './components/DiagramViewer';
import Header from './components/Header';
import StatusBar from './components/StatusBar';
import './App.css';

function App() {
  const [currentFile, setCurrentFile] = useState(null);
  const [plantUMLCode, setPlantUMLCode] = useState(`@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml`);
  // const [diagramData, setDiagramData] = useState(null);
  const [isOnline, setIsOnline] = useState(navigator.onLine);
  const [theme, setTheme] = useState('light');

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

  // 테마 변경 핸들러
  const toggleTheme = () => {
    const newTheme = theme === 'light' ? 'dark' : 'light';
    setTheme(newTheme);
    document.documentElement.setAttribute('data-theme', newTheme);
  };

  // PlantUML 코드 변경 핸들러
  const handleCodeChange = (newCode) => {
    setPlantUMLCode(newCode);
  };

  // 파일 선택 핸들러
  const handleFileSelect = (file) => {
    setCurrentFile(file);
  };

  return (
    <div className={`app ${theme}`}>
      <Header 
        theme={theme}
        onThemeToggle={toggleTheme}
        isOnline={isOnline}
      />
      
      <div className="app-content">
        <Layout
          leftPanel={
            <FileExplorer 
              onFileSelect={handleFileSelect}
              currentFile={currentFile}
            />
          }
          centerPanel={
            <CodeEditor
              code={plantUMLCode}
              onChange={handleCodeChange}
              theme={theme}
              currentFile={currentFile}
            />
          }
          rightPanel={
            <DiagramViewer
              plantUMLCode={plantUMLCode}
              theme={theme}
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
      />
    </div>
  );
}

export default App;
