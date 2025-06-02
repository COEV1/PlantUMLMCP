import React, { useState, useEffect } from 'react';
import { ResizablePanelGroup, ResizablePanel, ResizableHandle } from 'react-resizable-panels';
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
  const [diagramData, setDiagramData] = useState(null);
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
        <ResizablePanelGroup direction="horizontal">
          {/* 파일 탐색기 패널 */}
          <ResizablePanel defaultSize={20} minSize={15} maxSize={30}>
            <FileExplorer 
              onFileSelect={handleFileSelect}
              currentFile={currentFile}
            />
          </ResizablePanel>
          
          <ResizableHandle />
          
          {/* 코드 편집기 패널 */}
          <ResizablePanel defaultSize={50} minSize={30}>
            <CodeEditor
              code={plantUMLCode}
              onChange={handleCodeChange}
              theme={theme}
              currentFile={currentFile}
            />
          </ResizablePanel>
          
          <ResizableHandle />
          
          {/* 다이어그램 뷰어 패널 */}
          <ResizablePanel defaultSize={30} minSize={20}>
            <DiagramViewer
              plantUMLCode={plantUMLCode}
              diagramData={diagramData}
              theme={theme}
            />
          </ResizablePanel>
        </ResizablePanelGroup>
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
