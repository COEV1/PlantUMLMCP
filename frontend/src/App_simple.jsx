import { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [message] = useState('PlantUMLMCP is working!');
  const [files, setFiles] = useState([]);
  const [selectedFile, setSelectedFile] = useState(null);
  const [fileContent, setFileContent] = useState("@startuml\nAlice -> Bob: Hello Bob!\nBob -> Alice: Hello Alice!\n@enduml");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // 파일 목록 가져오기
  useEffect(() => {
    fetchFileList();
  }, []);

  const fetchFileList = async () => {
    try {
      setLoading(true);
      const response = await fetch('http://localhost:8000/api/files/list');
      const data = await response.json();
      setFiles(data.files || []);
      setError(null);
    } catch (err) {
      setError('파일 목록을 불러올 수 없습니다: ' + err.message);
      console.error('Error fetching file list:', err);
    } finally {
      setLoading(false);
    }
  };

  // 파일 내용 가져오기
  const loadFileContent = async (filename) => {
    try {
      const response = await fetch(`http://localhost:8000/api/files/content/${filename}`);
      const data = await response.json();
      setFileContent(data.content || '');
      setSelectedFile(filename);
    } catch (err) {
      setError('파일을 불러올 수 없습니다: ' + err.message);
      console.error('Error loading file:', err);
    }
  };

  // 파일 크기를 읽기 쉽게 변환
  const formatFileSize = (bytes) => {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return Math.round(bytes / 1024) + ' KB';
    return Math.round(bytes / (1024 * 1024)) + ' MB';
  };

  // 파일 수정 시간을 읽기 쉽게 변환
  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('ko-KR') + ' ' + date.toLocaleTimeString('ko-KR', { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className="App">
      <header style={{padding: '20px', backgroundColor: '#f0f0f0'}}>
        <h1>PlantUMLMCP - AI-Powered PlantUML Editor</h1>
        <p>{message}</p>
        {selectedFile && <p style={{fontSize: '0.9em', color: '#666'}}>현재 파일: {selectedFile}</p>}
      </header>
      
      <main style={{padding: '20px'}}>
        <div style={{display: 'grid', gridTemplateColumns: '1fr 2fr 1fr', gap: '10px', height: '500px'}}>
          {/* File Explorer */}
          <div style={{border: '1px solid #ccc', padding: '10px', overflow: 'auto'}}>
            <h3>File Explorer</h3>
            {loading && <p>파일 목록 로딩 중...</p>}
            {error && <p style={{color: 'red', fontSize: '0.9em'}}>{error}</p>}
            
            <div style={{marginBottom: '10px'}}>
              <button 
                onClick={fetchFileList}
                style={{
                  padding: '5px 10px',
                  backgroundColor: '#007acc',
                  color: 'white',
                  border: 'none',
                  borderRadius: '3px',
                  cursor: 'pointer',
                  fontSize: '0.8em'
                }}
              >
                새로고침
              </button>
              <span style={{marginLeft: '10px', fontSize: '0.8em', color: '#666'}}>
                총 {files.length}개 파일
              </span>
            </div>

            {files.length > 0 ? (
              <div>
                {files.map((file, index) => (
                  <div 
                    key={index}
                    onClick={() => loadFileContent(file.name)}
                    style={{
                      padding: '8px',
                      margin: '5px 0',
                      border: selectedFile === file.name ? '2px solid #007acc' : '1px solid #ddd',
                      borderRadius: '4px',
                      cursor: 'pointer',
                      backgroundColor: selectedFile === file.name ? '#f0f8ff' : '#fff',
                      transition: 'all 0.2s'
                    }}
                    onMouseEnter={(e) => {
                      if (selectedFile !== file.name) {
                        e.target.style.backgroundColor = '#f9f9f9';
                      }
                    }}
                    onMouseLeave={(e) => {
                      if (selectedFile !== file.name) {
                        e.target.style.backgroundColor = '#fff';
                      }
                    }}
                  >
                    <div style={{fontWeight: 'bold', fontSize: '0.9em', color: '#333'}}>
                      📄 {file.name}
                    </div>
                    <div style={{fontSize: '0.7em', color: '#666', marginTop: '2px'}}>
                      {formatFileSize(file.size)} • {formatDate(file.modified)}
                    </div>
                  </div>
                ))}
              </div>
            ) : !loading && (
              <p style={{color: '#999', fontSize: '0.9em'}}>파일이 없습니다.</p>
            )}
          </div>
          
          {/* Code Editor */}
          <div style={{border: '1px solid #ccc', padding: '10px'}}>
            <h3>Code Editor</h3>
            <textarea 
              style={{
                width: '100%', 
                height: '400px',
                fontFamily: 'monospace',
                fontSize: '12px',
                border: '1px solid #ddd',
                borderRadius: '4px',
                padding: '10px'
              }} 
              placeholder="PlantUML 코드를 입력하세요..."
              value={fileContent}
              onChange={(e) => setFileContent(e.target.value)}
            />
          </div>
          
          {/* Diagram Viewer */}
          <div style={{border: '1px solid #ccc', padding: '10px'}}>
            <h3>Diagram Viewer</h3>
            <p>다이어그램 미리보기 영역</p>
            {selectedFile && (
              <div style={{fontSize: '0.8em', color: '#666', marginTop: '10px'}}>
                <strong>로드된 파일:</strong><br/>
                {selectedFile}<br/>
                <strong>코드 길이:</strong> {fileContent.length} 문자
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
