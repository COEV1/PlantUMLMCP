import React, { useRef, useEffect, useState, useCallback } from 'react';
import Editor from '@monaco-editor/react';
import { 
  Save, FileText, Settings, Search, RotateCcw,
  Maximize2, Minimize2, AlertCircle, CheckCircle, Zap, Users
} from 'lucide-react';
import { registerPlantUMLLanguage, createCompletionItems } from '../utils/plantUMLLanguage';
import { usePlantUMLValidator } from '../hooks/usePlantUMLValidator';
import useRealTimeAICollaboration from '../hooks/useRealTimeAICollaboration';
import ErrorPanel from './ErrorPanel';
import RealTimeCollaborationPanel from './ai/RealTimeCollaborationPanel';
import './CodeEditor.css';
import './ai/RealTimeCollaborationPanel.css';

const CodeEditor = ({ 
  code, onChange, theme, currentFile, onSave, onValidationChange, 
  isReadOnly = false, isAIAvailable = false 
}) => {
  const editorRef = useRef(null);
  const monacoRef = useRef(null);
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [showSettings, setShowSettings] = useState(false);
  const [editorSettings, setEditorSettings] = useState({
    fontSize: 14, minimap: false, wordWrap: 'on', lineNumbers: 'on',
    tabSize: 2, insertSpaces: true, autoIndent: 'advanced'
  });

  // 고급 검증 시스템 사용
  const {
    validationResults,
    isValidating,
    errorStats,
    validateCode,
    applyAutoFix,
    hasErrors,
    canAutoFix
  } = usePlantUMLValidator();

  // 실시간 AI 협업 시스템
  const {
    isCollaborating,
    isAnalyzing,
    suggestions,
    feedback,
    completions,
    toggleCollaboration,
    applySuggestion,
    updateCursor,
    hasActiveSuggestions
  } = useRealTimeAICollaboration({
    currentCode: code,
    onCodeUpdate: onChange,
    isAIAvailable,
    debounceMs: 1500,
    maxSuggestions: 3
  });

  const handleEditorDidMount = useCallback((editor, monaco) => {
    editorRef.current = editor;
    monacoRef.current = monaco;
    
    registerPlantUMLLanguage(monaco);
    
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
          ...item, range
        }));

        return { suggestions };
      }
    });

    editor.onDidChangeModelContent(() => {
      const value = editor.getValue();
      onChange?.(value);
      
      // 디바운싱된 검증 실행
      setTimeout(() => {
        validateCode(value);
      }, 300);
    });

    // 커서 위치 추적 (실시간 협업용)
    editor.onDidChangeCursorPosition((e) => {
      updateCursor(e.position.lineNumber - 1, e.position.column - 1);
    });

    // 키보드 단축키
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.KeyS, () => {
      handleSave();
    });
  }, [onChange, validateCode, updateCursor]);
  // 검증 결과 변경 시 부모 컴포넌트에 알림
  useEffect(() => {
    onValidationChange?.(validationResults);
  }, [validationResults, onValidationChange]);

  // 에디터에 마커 표시
  useEffect(() => {
    if (editorRef.current && monacoRef.current && validationResults.length > 0) {
      const model = editorRef.current.getModel();
      if (model) {
        const markers = validationResults.map(error => ({
          startLineNumber: error.line,
          startColumn: error.column,
          endLineNumber: error.line,
          endColumn: error.column + 10,
          message: error.message,
          severity: error.severity === 'error' ? 
            monacoRef.current.MarkerSeverity.Error : 
            monacoRef.current.MarkerSeverity.Warning
        }));
        
        monacoRef.current.editor.setModelMarkers(model, 'plantuml', markers);
      }
    }
  }, [validationResults]);

  const handleSave = useCallback(() => {
    if (onSave) {
      onSave(editorRef.current?.getValue() || '');
    }
  }, [onSave]);

  const handleAutoFix = useCallback((errorId) => {
    const currentCode = editorRef.current?.getValue() || '';
    const fixedCode = applyAutoFix(currentCode, errorId);
    if (fixedCode !== currentCode) {
      editorRef.current?.setValue(fixedCode);
      onChange?.(fixedCode);
    }
  }, [applyAutoFix, onChange]);

  const handleErrorClick = useCallback((error) => {
    if (editorRef.current) {
      editorRef.current.setPosition({
        lineNumber: error.line,
        column: error.column
      });
      editorRef.current.focus();
    }
  }, []);

  const toggleFullscreen = useCallback(() => {
    setIsFullscreen(prev => !prev);
  }, []);

  return (
    <div className={`code-editor ${isFullscreen ? 'fullscreen' : ''}`}>
      <div className="editor-header">
        <div className="editor-title">
          <FileText size={16} />
          <span>{currentFile ? currentFile.name : 'Untitled.puml'}</span>
          <div className="validation-status">
            {isValidating && <div className="spinner" />}
            {hasErrors && <AlertCircle size={14} className="error-icon" />}
            {!hasErrors && !isValidating && validationResults.length === 0 && (
              <CheckCircle size={14} className="success-icon" />
            )}
            <span className="status-text">
              {isValidating ? '검증 중...' : 
               hasErrors ? `${errorStats.errors}개 오류` :
               errorStats.warnings > 0 ? `${errorStats.warnings}개 경고` : '정상'}
            </span>
          </div>
        </div>
        
        <div className="editor-actions">
          {/* 실시간 AI 협업 토글 */}
          {isAIAvailable && (
            <button 
              onClick={toggleCollaboration}
              title={isCollaborating ? "실시간 협업 끄기" : "실시간 협업 켜기"}
              className={`action-btn collaboration-btn ${isCollaborating ? 'active' : ''}`}
            >
              <Users size={16} />
              {isAnalyzing && <div className="analyzing-dot" />}
            </button>
          )}
          
          {canAutoFix && (
            <button 
              onClick={() => {
                const autoFixableError = validationResults.find(err => err.autoFix);
                if (autoFixableError) {
                  handleAutoFix(autoFixableError.id);
                }
              }}
              title="자동 수정"
              className="action-btn auto-fix-btn"
            >
              <Zap size={16} />
            </button>
          )}
          
          <button onClick={handleSave} title="저장 (Ctrl+S)" className="action-btn">
            <Save size={16} />
          </button>
          
          <button onClick={toggleFullscreen} title="전체화면" className="action-btn">
            {isFullscreen ? <Minimize2 size={16} /> : <Maximize2 size={16} />}
          </button>
        </div>
      </div>

      {validationResults.length > 0 && (
        <ErrorPanel 
          errors={validationResults}
          onErrorClick={handleErrorClick}
          onAutoFix={handleAutoFix}
        />
      )}
      
      <div className="editor-container">
        <Editor
          height="100%"
          language="plantuml"
          value={code}
          onChange={onChange}
          onMount={handleEditorDidMount}
          theme={theme === 'dark' ? 'vs-dark' : 'vs-light'}
          options={{
            ...editorSettings,
            readOnly: isReadOnly,
            automaticLayout: true,
            scrollBeyondLastLine: false,
            quickSuggestions: true,
            suggestOnTriggerCharacters: true
          }}
        />
      </div>

      {/* 실시간 AI 협업 패널 */}
      {isCollaborating && isAIAvailable && (
        <div className="realtime-collaboration-section">
          <RealTimeCollaborationPanel
            isCollaborating={isCollaborating}
            isAnalyzing={isAnalyzing}
            suggestions={suggestions}
            feedback={feedback}
            completions={completions}
            onToggleCollaboration={toggleCollaboration}
            onApplySuggestion={applySuggestion}
            theme={theme}
            className="editor-collaboration-panel"
          />
        </div>
      )}
    </div>
  );
};

export default CodeEditor;
