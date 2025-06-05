import React, { useRef, useEffect, useState, useCallback } from 'react';
import Editor from '@monaco-editor/react';
import { 
  Save, 
  Download, 
  FileText, 
  Settings, 
  Search, 
  RotateCcw,
  Maximize2,
  Minimize2,
  AlertCircle,
  CheckCircle
} from 'lucide-react';
import { registerPlantUMLLanguage, createCompletionItems } from '../utils/plantUMLLanguage';
import './CodeEditor.css';

const CodeEditor = ({ 
  code, 
  onChange, 
  theme, 
  currentFile,
  onSave,
  onValidationChange,
  isReadOnly = false 
}) => {
  const editorRef = useRef(null);
  const monacoRef = useRef(null);
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [validationErrors, setValidationErrors] = useState([]);
  const [isValidating, setIsValidating] = useState(false);
  const [showSettings, setShowSettings] = useState(false);
  const [editorSettings, setEditorSettings] = useState({
    fontSize: 14,
    minimap: false,
    wordWrap: 'on',
    lineNumbers: 'on',
    tabSize: 2,
    insertSpaces: true,
    autoIndent: 'advanced',
    formatOnPaste: true,
    formatOnType: true
  });
  const handleEditorDidMount = useCallback((editor, monaco) => {
    editorRef.current = editor;
    monacoRef.current = monaco;
    
    // PlantUML 언어 등록
    registerPlantUMLLanguage(monaco);
    
    // 자동완성 제공자 등록
    monaco.languages.registerCompletionItemProvider('plantuml', {
      provideCompletionItems: (model, position) => {
        const word = model.getWordUntilPosition(position);
        const range = {
          startLineNumber: position.lineNumber,
          endLineNumber: position.lineNumber,
          startColumn: word.startColumn,
          endColumn: word.endColumn
        };

        const suggestions = createCompletionItems(monaco).map(item => ({
          ...item,
          range
        }));

        return { suggestions };
      }
    });

    // 문서 포맷팅 제공자 등록
    monaco.languages.registerDocumentFormattingEditProvider('plantuml', {
      provideDocumentFormattingEdits: (model) => {
        const content = model.getValue();
        const lines = content.split('\n');
        let indentLevel = 0;
        
        const formattedLines = lines.map(line => {
          const trimmed = line.trim();
          if (!trimmed) return '';
          
          // 들여쓰기 감소 패턴
          if (trimmed.match(/^(endif|endwhile|end|@enduml|endnote|end box)/)) {
            indentLevel = Math.max(0, indentLevel - 1);
          }
          
          const formatted = '  '.repeat(indentLevel) + trimmed;
          
          // 들여쓰기 증가 패턴
          if (trimmed.match(/^(if|while|group|box|note|@startuml|class|interface|package)/)) {
            indentLevel++;
          }
          
          return formatted;
        });
        
        return [{
          range: model.getFullModelRange(),
          text: formattedLines.join('\n')
        }];
      }
    });

    // 에디터 이벤트 리스너
    editor.onDidChangeModelContent(() => {
      const value = editor.getValue();
      onChange?.(value);
      validateCode(value);
    });

    // 키보드 단축키
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.KeyS, () => {
      handleSave();
    });

    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.KeyD, () => {
      editor.getAction('editor.action.formatDocument').run();
    });
  }, [onChange]);
            endColumn: line.length + 1
          });
        }
      });

      // 구조적 검사
      if (!hasStart && code.trim().length > 0) {
        errors.push({
          severity: 'error',
          message: '@startuml로 다이어그램을 시작해야 합니다.',
          startLineNumber: 1,
          startColumn: 1,
          endLineNumber: 1,
          endColumn: 1
        });
      }

      if (!hasEnd && hasStart) {
        errors.push({
          severity: 'error',
          message: '@enduml로 다이어그램을 종료해야 합니다.',
          startLineNumber: lines.length,
          startColumn: 1,
          endLineNumber: lines.length,
          endColumn: (lines[lines.length - 1]?.length || 0) + 1
        });
      }

      if (braceBalance !== 0) {
        errors.push({
          severity: 'error',
          message: `중괄호가 ${braceBalance > 0 ? '열린' : '닫힌'} 상태입니다.`,
          startLineNumber: 1,
          startColumn: 1,
          endLineNumber: 1,
          endColumn: 1
        });
      }

      setValidationErrors(errors);
      onValidationChange?.(errors);

      // Monaco 에디터에 마커 설정
      if (editorRef.current && monacoRef.current) {
        const model = editorRef.current.getModel();
        if (model) {
          monacoRef.current.editor.setModelMarkers(model, 'plantuml', errors.map(error => ({
            startLineNumber: error.startLineNumber,
            startColumn: error.startColumn,
            endLineNumber: error.endLineNumber,
            endColumn: error.endColumn,
            message: error.message,
            severity: error.severity === 'error' ? 
              monacoRef.current.MarkerSeverity.Error : 
              monacoRef.current.MarkerSeverity.Warning
          })));
        }
      }

    } catch (error) {
      console.error('검증 중 오류 발생:', error);
    } finally {
      setIsValidating(false);
    }
  }, [onValidationChange]);

  const handleEditorChange = useCallback((value) => {
    onChange?.(value || '');
  }, [onChange]);

  const handleSave = useCallback(() => {
    if (onSave) {
      onSave(editorRef.current?.getValue() || '');
    }
  }, [onSave]);

  const toggleFullscreen = useCallback(() => {
    setIsFullscreen(prev => !prev);
  }, []);

  const formatDocument = useCallback(() => {
    if (editorRef.current) {
      editorRef.current.getAction('editor.action.formatDocument').run();
    }
  }, []);

  const findAndReplace = useCallback(() => {
    if (editorRef.current) {
      editorRef.current.getAction('editor.action.startFindReplaceAction').run();
    }
  }, []);

  // 파일 변경 시 에디터 내용 업데이트
  useEffect(() => {
    if (editorRef.current && currentFile?.content !== undefined) {
      const currentValue = editorRef.current.getValue();
      if (currentValue !== currentFile.content) {
        editorRef.current.setValue(currentFile.content);
      }
    }
  }, [currentFile]);

  return (
    <div className={`code-editor ${isFullscreen ? 'fullscreen' : ''}`}>
      <div className="editor-header">
        <div className="editor-title">
          <FileText size={16} />
          <span>{currentFile ? currentFile.name : 'Untitled.puml'}</span>
          {validationErrors.length > 0 && (
            <div className="validation-status">
              {validationErrors.some(e => e.severity === 'error') ? (
                <AlertCircle size={16} className="error-icon" />
              ) : (
                <AlertCircle size={16} className="warning-icon" />
              )}
            </div>
          )}
          {isValidating && (
            <div className="validating-spinner">
              <div className="spinner"></div>
            </div>
          )}
        </div>
        
        <div className="editor-actions">
          <button 
            onClick={handleSave} 
            title="저장 (Ctrl+S)"
            disabled={isReadOnly}
            className="action-btn save-btn"
          >
            <Save size={16} />
          </button>
          
          <button 
            onClick={formatDocument} 
            title="포맷팅 (Ctrl+D)"
            className="action-btn"
          >
            <RotateCcw size={16} />
          </button>
          
          <button 
            onClick={findAndReplace} 
            title="찾기 및 바꾸기 (Ctrl+H)"
            className="action-btn"
          >
            <Search size={16} />
          </button>
          
          <button 
            onClick={() => setShowSettings(prev => !prev)} 
            title="설정"
            className="action-btn"
          >
            <Settings size={16} />
          </button>
          
          <button 
            onClick={toggleFullscreen} 
            title="전체화면 (F11)"
            className="action-btn"
          >
            {isFullscreen ? <Minimize2 size={16} /> : <Maximize2 size={16} />}
          </button>
        </div>
      </div>

      {validationErrors.length > 0 && (
        <div className="validation-panel">
          <div className="validation-header">
            <span>문제 {validationErrors.length}개</span>
          </div>
          <div className="validation-list">
            {validationErrors.map((error, index) => (
              <div 
                key={index} 
                className={`validation-item ${error.severity}`}
                onClick={() => {
                  if (editorRef.current) {
                    editorRef.current.setPosition({
                      lineNumber: error.startLineNumber,
                      column: error.startColumn
                    });
                    editorRef.current.focus();
                  }
                }}
              >
                <AlertCircle size={14} />
                <div className="validation-content">
                  <div className="validation-message">{error.message}</div>
                  <div className="validation-location">
                    줄 {error.startLineNumber}, 열 {error.startColumn}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
      
      <div className="editor-container">
        <Editor
          height="100%"
          language="plantuml"
          value={code}
          onChange={handleEditorChange}
          onMount={handleEditorDidMount}
          theme={theme === 'dark' ? 'vs-dark' : 'vs-light'}
          options={{
            ...editorSettings,
            readOnly: isReadOnly,
            automaticLayout: true,
            scrollBeyondLastLine: false,
            mouseWheelZoom: true,
            contextmenu: true,
            quickSuggestions: true,
            suggestOnTriggerCharacters: true,
            acceptSuggestionOnEnter: 'on',
            bracketPairColorization: { enabled: true },
            guides: {
              bracketPairs: true,
              indentation: true
            },
            folding: true,
            foldingHighlight: true,
            showFoldingControls: 'always',
            selectionHighlight: true,
            occurrencesHighlight: true,
            fontLigatures: true,
            smoothScrolling: true
          }}
        />
      </div>

      {/* 상태바 */}
      <div className="editor-status-bar">
        <div className="status-left">
          <span>PlantUML</span>
          {currentFile && (
            <span>• {currentFile.name}</span>
          )}
        </div>
        <div className="status-right">
          {validationErrors.length > 0 ? (
            <span className="status-validation">
              {validationErrors.filter(e => e.severity === 'error').length > 0 && (
                <span className="error-count">
                  ❌ {validationErrors.filter(e => e.severity === 'error').length}
                </span>
              )}
              {validationErrors.filter(e => e.severity === 'warning').length > 0 && (
                <span className="warning-count">
                  ⚠️ {validationErrors.filter(e => e.severity === 'warning').length}
                </span>
              )}
            </span>
          ) : !isValidating && (
            <span className="status-ok">
              <CheckCircle size={14} /> 정상
            </span>
          )}
        </div>
      </div>
    </div>
  );
};

export default CodeEditor;
