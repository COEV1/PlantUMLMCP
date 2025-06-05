/**
 * 실시간 렌더링 기능 테스트 컴포넌트
 */

import React, { useState } from 'react';
import DiagramViewer from '../components/DiagramViewer';
import CodeEditor from '../components/CodeEditor';

const RealTimeTest = () => {
  const [code, setCode] = useState(`@startuml
Alice -> Bob: Authentication Request
Bob --> Alice: Authentication Response
@enduml`);
  
  const [validationErrors, setValidationErrors] = useState([]);
  const [theme, setTheme] = useState('light');

  const handleCodeChange = (newCode) => {
    setCode(newCode);
  };

  const handleValidationChange = (errors) => {
    setValidationErrors(errors);
  };

  return (
    <div style={{ padding: '20px' }}>
      <h1>실시간 PlantUML 렌더링 테스트</h1>
      
      <div style={{ marginBottom: '20px', display: 'flex', gap: '10px' }}>
        <button 
          onClick={() => setTheme(theme === 'light' ? 'dark' : 'light')}
          style={{ padding: '8px 16px' }}
        >
          테마: {theme}
        </button>
        
        <button 
          onClick={() => setCode('@startuml\nstart\n:Hello World;\nstop\n@enduml')}
          style={{ padding: '8px 16px' }}
        >
          액티비티 샘플
        </button>
        
        <button 
          onClick={() => setCode('@startuml\nclass User {\n  +name: String\n  +login()\n}\n@enduml')}
          style={{ padding: '8px 16px' }}
        >
          클래스 샘플
        </button>
      </div>
      
      <div style={{ display: 'flex', height: '600px', gap: '20px' }}>
        <div style={{ flex: 1, border: '1px solid #ccc' }}>
          <CodeEditor 
            code={code}
            onChange={handleCodeChange}
            theme={theme}
            onValidationChange={handleValidationChange}
          />
        </div>
        
        <div style={{ flex: 1, border: '1px solid #ccc' }}>
          <DiagramViewer 
            plantUMLCode={code}
            theme={theme}
            validationErrors={validationErrors}
            isOnline={true}
          />
        </div>
      </div>
    </div>
  );
};

export default RealTimeTest;
