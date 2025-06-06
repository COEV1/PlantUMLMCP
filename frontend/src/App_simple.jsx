import { useState } from 'react';
import './App.css';

function App() {
  const [message] = useState('PlantUMLMCP is working!');

  return (
    <div className="App">
      <header style={{padding: '20px', backgroundColor: '#f0f0f0'}}>
        <h1>PlantUMLMCP - AI-Powered PlantUML Editor</h1>
        <p>{message}</p>
      </header>
      
      <main style={{padding: '20px'}}>
        <div style={{display: 'grid', gridTemplateColumns: '1fr 2fr 1fr', gap: '10px', height: '500px'}}>
          <div style={{border: '1px solid #ccc', padding: '10px'}}>
            <h3>File Explorer</h3>
            <p>파일 탐색기 영역</p>
          </div>
          
          <div style={{border: '1px solid #ccc', padding: '10px'}}>
            <h3>Code Editor</h3>
            <textarea 
              style={{width: '100%', height: '400px'}} 
              placeholder="PlantUML 코드를 입력하세요..."
              defaultValue="@startuml\nAlice -> Bob: Hello Bob!\nBob -> Alice: Hello Alice!\n@enduml"
            />
          </div>
          
          <div style={{border: '1px solid #ccc', padding: '10px'}}>
            <h3>Diagram Viewer</h3>
            <p>다이어그램 미리보기 영역</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
