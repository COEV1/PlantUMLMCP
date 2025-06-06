import { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [message] = useState('PlantUMLMCP is working!');
  const [files, setFiles] = useState([]);
  const [selectedFile, setSelectedFile] = useState(null);
  const [fileContent, setFileContent] = useState("@startuml\nAlice -> Bob: Hello Bob!\nBob -> Alice: Hello Alice!\n@enduml");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [diagramSvg, setDiagramSvg] = useState(null);
  const [renderLoading, setRenderLoading] = useState(false);
  const [lastRenderedCode, setLastRenderedCode] = useState('');

  // 파일 목록 가져오기
  useEffect(() => {
    fetchFileList();
  }, []);

  // 초기 다이어그램 렌더링
  useEffect(() => {
    if (fileContent && fileContent !== lastRenderedCode) {
      renderDiagram(fileContent);
    }
  }, [fileContent]);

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

  // PlantUML 다이어그램 렌더링
  const renderDiagram = async (code) => {
    if (!code.trim()) {
      setDiagramSvg(null);
      return;
    }

    try {
      setRenderLoading(true);
      const response = await fetch('http://localhost:8000/api/plantuml/render', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          code: code,
          format: 'svg'
        })
      });
      
      const data = await response.json();
      
      if (data.success && data.data) {
        setDiagramSvg(data.data);
        setLastRenderedCode(code);
        setError(null);
      } else {
        setError('다이어그램 렌더링 실패: ' + (data.error || '알 수 없는 오류'));
        setDiagramSvg(null);
      }
    } catch (err) {
      setError('렌더링 요청 실패: ' + err.message);
      setDiagramSvg(null);
      console.error('Error rendering diagram:', err);
    } finally {
      setRenderLoading(false);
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
          <div style={{border: '1px solid #ccc', padding: '10px', overflow: 'auto'}}>
            <h3>Diagram Viewer</h3>
            
            {/* 렌더링 버튼 */}
            <div style={{marginBottom: '10px'}}>
              <button 
                onClick={() => renderDiagram(fileContent)}
                disabled={renderLoading || !fileContent.trim()}
                style={{
                  padding: '8px 16px',
                  backgroundColor: renderLoading ? '#ccc' : '#28a745',
                  color: 'white',
                  border: 'none',
                  borderRadius: '4px',
                  cursor: renderLoading ? 'not-allowed' : 'pointer',
                  fontSize: '0.9em',
                  marginRight: '10px'
                }}
              >
                {renderLoading ? '렌더링 중...' : '다이어그램 렌더링'}
              </button>
              
              {diagramSvg && (
                <span style={{fontSize: '0.8em', color: '#28a745'}}>
                  ✅ 렌더링 완료
                </span>
              )}
            </div>

            {/* 다이어그램 표시 영역 */}
            <div style={{
              border: '1px solid #eee',
              borderRadius: '4px',
              padding: '10px',
              backgroundColor: '#f9f9f9',
              minHeight: '200px',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center'
            }}>
              {renderLoading ? (
                <div style={{textAlign: 'center', color: '#666'}}>
                  <p>🔄 다이어그램 생성 중...</p>
                </div>
              ) : diagramSvg ? (
                <div 
                  style={{width: '100%', textAlign: 'center'}}
                  dangerouslySetInnerHTML={{__html: diagramSvg}}
                />
              ) : (
                <div style={{textAlign: 'center', color: '#999'}}>
                  <p>📊 다이어그램이 여기에 표시됩니다</p>
                  <p style={{fontSize: '0.8em'}}>
                    PlantUML 코드를 입력하고 '다이어그램 렌더링' 버튼을 클릭하세요
                  </p>
                </div>
              )}
            </div>

            {/* 파일 정보 */}
            {selectedFile && (
              <div style={{fontSize: '0.8em', color: '#666', marginTop: '10px'}}>
                <strong>로드된 파일:</strong><br/>
                {selectedFile}<br/>
                <strong>코드 길이:</strong> {fileContent.length} 문자<br/>
                <strong>렌더링 상태:</strong> {diagramSvg ? '완료' : '대기중'}
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
