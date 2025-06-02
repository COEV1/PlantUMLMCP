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

  // PlantUML 키워드 및 문법 정의
  const plantUMLKeywords = [
    // 기본 키워드
    '@startuml', '@enduml', '@startmindmap', '@endmindmap',
    '@startsalt', '@endsalt', '@startgantt', '@endgantt',
    
    // 시퀀스 다이어그램
    'participant', 'actor', 'boundary', 'control', 'entity', 'database', 'collections', 'queue',
    'activate', 'deactivate', 'destroy', 'create', 'autonumber', 'hide', 'show',
    'box', 'end box', 'group', 'else', 'opt', 'loop', 'par', 'break', 'critical',
    'note left', 'note right', 'note over', 'rnote', 'hnote',
    
    // 클래스 다이어그램  
    'class', 'interface', 'abstract', 'enum', 'annotation', 'circle', 'diamond',
    'extends', 'implements', 'package', 'namespace', 'together',
    'skinparam', 'stereotype', 'spot', 'tagged',
    
    // 유스케이스 다이어그램
    'usecase', 'rectangle', 'folder', 'frame', 'cloud', 'node',
    'artifact', 'component', 'file', 'storage', 'person',
    
    // 액티비티 다이어그램
    'start', 'stop', 'end', 'kill', 'detach', 'if', 'then', 'endif',
    'while', 'endwhile', 'repeat', 'backward', 'fork', 'join',
    'split', 'again', 'floating',
    
    // 스타일링
    'title', 'header', 'footer', 'legend', 'caption', 'scale',
    'skinparam', 'style', 'color', 'monochrome', 'handwritten',
    'transparent', 'shadowing', 'linetype', 'background',
    
    // 공통
    'as', 'alias', 'top', 'bottom', 'left', 'right', 'up', 'down',
    'hide', 'show', 'remove', 'restore'
  ];

  const plantUMLOperators = [
    '->', '-->', '<-', '<--', '<->', '<-->', '->>', '<<-',
    '..>', '<..', '.>', '<.', 'o->', '<-o', '*->', '<-*',
    '||', '|=', '+=', '||=', '=||', '+=+', '+==+',
    '--|>', '<|--', '-up->', '-down->', '-left->', '-right->',
    '==', '!=', '<', '>', '<=', '>=', '&&', '||', '!',
    '|', '||', '&', '&&'
  ];

  const plantUMLBuiltins = [
    'true', 'false', 'null', 'void', 'public', 'private', 'protected', 'static',
    'final', 'abstract', 'String', 'int', 'boolean', 'long', 'double', 'float',
    'char', 'byte', 'short', 'List', 'Map', 'Set', 'Collection'
  ];

  const handleEditorDidMount = useCallback((editor, monaco) => {
    editorRef.current = editor;
    
    // PlantUML 언어 등록
    if (!monaco.languages.getLanguages().find(lang => lang.id === 'plantuml')) {
      monaco.languages.register({ id: 'plantuml' });
      
      // 고급 문법 정의
      monaco.languages.setMonarchTokensProvider('plantuml', {
        keywords: plantUMLKeywords,
        operators: plantUMLOperators,
        builtins: plantUMLBuiltins,
        
        tokenizer: {
          root: [
            // 시작/종료 태그
            [/@(start|end)\w+/, 'keyword.control'],
            
            // 키워드
            [/\b(participant|actor|boundary|control|entity|database|class|interface|enum|usecase|package)\b/, 'keyword'],
            
            // 타입 키워드
            [/\b(public|private|protected|static|final|abstract)\b/, 'keyword.other'],
            
            // 연산자
            [/-->|->|<--|<-|<->|<-->|\.\.>|<\.\.|o->|<-o|\*->|<-\*/, 'operator'],
            
            // 스타일 지시어
            [/!theme|!include|!define|!definelong|!enddefinelong|!function|!procedure|!return/, 'keyword.directive'],
            
            // 색상
            [/#[0-9A-Fa-f]{6}|#[0-9A-Fa-f]{3}/, 'constant.other.color'],
            
            // 문자열
            [/"([^"\\]|\\.)*$/, 'string.invalid'],  // 미완성 문자열
            [/"/, 'string', '@string_double'],
            [/'/, 'string', '@string_single'],
            
            // 숫자
            [/\b\d+(\.\d+)?\b/, 'constant.numeric'],
            
            // 주석
            [/'.*$/, 'comment'],
            [/\/\/.*$/, 'comment'],
            [/\/\*/, 'comment', '@comment'],
            
            // 식별자
            [/[a-zA-Z_]\w*/, {
              cases: {
                '@keywords': 'keyword',
                '@builtins': 'type.identifier',
                '@default': 'identifier'
              }
            }],
            
            // 기호
            [/[{}()\[\]]/, 'delimiter.bracket'],
            [/[<>](!?\=)?/, 'operator'],
            [/[=!]=?/, 'operator'],
            [/&&|\|\|/, 'operator'],
            [/[+\-*/%]/, 'operator'],
            [/[,;]/, 'delimiter'],
          ],
          
          string_double: [
            [/[^\\"]+/, 'string'],
            [/\\./, 'string.escape'],
            [/"/, 'string', '@pop']
          ],
          
          string_single: [
            [/[^\\']+/, 'string'],
            [/\\./, 'string.escape'],
            [/'/, 'string', '@pop']
          ],
          
          comment: [
            [/[^\/*]+/, 'comment'],
            [/\*\//, 'comment', '@pop'],
            [/[\/*]/, 'comment']
          ]
        }
      });

      // 자동완성 제공자
      monaco.languages.registerCompletionItemProvider('plantuml', {
        provideCompletionItems: (model, position) => {
          const word = model.getWordUntilPosition(position);
          const range = {
            startLineNumber: position.lineNumber,
            endLineNumber: position.lineNumber,
            startColumn: word.startColumn,
            endColumn: word.endColumn
          };

          return {
            suggestions: [
              // 기본 구조
              {
                label: '@startuml',
                kind: monaco.languages.CompletionItemKind.Snippet,
                insertText: '@startuml\n${1:Title}\n\n$0\n@enduml',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: 'PlantUML 다이어그램 시작',
                range: range
              },
              
              // 시퀀스 다이어그램
              {
                label: 'participant',
                kind: monaco.languages.CompletionItemKind.Keyword,
                insertText: 'participant "${1:Name}" as ${2:Alias}',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: '시퀀스 다이어그램 참여자',
                range: range
              },
              
              {
                label: 'sequence_interaction',
                kind: monaco.languages.CompletionItemKind.Snippet,
                insertText: '${1:Actor1} -> ${2:Actor2}: ${3:Message}\n${2:Actor2} --> ${1:Actor1}: ${4:Response}',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: '시퀀스 상호작용',
                range: range
              },
              
              // 클래스 다이어그램
              {
                label: 'class',
                kind: monaco.languages.CompletionItemKind.Snippet,
                insertText: 'class ${1:ClassName} {\n  ${2:+field: Type}\n  ${3:+method(): ReturnType}\n}',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: '클래스 정의',
                range: range
              },
              
              {
                label: 'interface',
                kind: monaco.languages.CompletionItemKind.Snippet,
                insertText: 'interface ${1:InterfaceName} {\n  ${2:+method(): ReturnType}\n}',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: '인터페이스 정의',
                range: range
              },
              
              // 유스케이스 다이어그램
              {
                label: 'usecase',
                kind: monaco.languages.CompletionItemKind.Keyword,
                insertText: 'usecase "${1:Use Case Name}" as ${2:UC1}',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: '유스케이스 정의',
                range: range
              },
              
              // 액티비티 다이어그램
              {
                label: 'activity_flow',
                kind: monaco.languages.CompletionItemKind.Snippet,
                insertText: 'start\n:${1:Activity};\nif (${2:condition}?) then (yes)\n  :${3:Action};\nelse (no)\n  :${4:Alternative};\nendif\nstop',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: '액티비티 플로우',
                range: range
              },
              
              // 스타일링
              {
                label: 'skinparam',
                kind: monaco.languages.CompletionItemKind.Snippet,
                insertText: 'skinparam ${1:parameter} ${2:value}',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: '스킨 파라미터 설정',
                range: range
              },
              
              // 테마
              {
                label: '!theme',
                kind: monaco.languages.CompletionItemKind.Keyword,
                insertText: '!theme ${1|plain,amiga,aws-orange,blueprint,cerulean,cerulean-outline,cloudscape-design,crt-amber,crt-green,hacker,lightgray,mars,materia,materia-outline,metal,mimeograph,minty,plain,resume-light,resume-dark,sandstone,silver,sketchy,sketchy-outline,spacelab,toy,united,vibrant|}',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: 'PlantUML 테마 적용',
                range: range
              },
              
              // 주석
              {
                label: 'note',
                kind: monaco.languages.CompletionItemKind.Snippet,
                insertText: 'note ${1|left,right,top,bottom|} of ${2:element}\n  ${3:Note content}\nend note',
                insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                documentation: '노트 추가',
                range: range
              }
              
              // 키워드 자동완성
              ...plantUMLKeywords.map(keyword => ({
                label: keyword,
                kind: monaco.languages.CompletionItemKind.Keyword,
                insertText: keyword,
                range: range
              }))
            ]
          };
        }
      });

      // 구문 검증
      monaco.languages.registerDocumentFormattingEditProvider('plantuml', {
        provideDocumentFormattingEdits: (model) => {
          const content = model.getValue();
          // 기본적인 들여쓰기 정리
          const lines = content.split('\n');
          let indentLevel = 0;
          const formattedLines = lines.map(line => {
            const trimmed = line.trim();
            if (!trimmed) return '';
            
            // 들여쓰기 감소 패턴
            if (trimmed.match(/^(endif|endwhile|end|@enduml|endnote)/)) {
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
    }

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
  }, [onChange, plantUMLKeywords, plantUMLOperators, plantUMLBuiltins]);

  // 코드 검증 함수
  const validateCode = useCallback(async (code) => {
    if (!code.trim()) {
      setValidationErrors([]);
      setIsValidating(false);
      onValidationChange?.([]);
      return;
    }

    setIsValidating(true);
    const errors = [];

    try {
      // 기본적인 구문 검사
      const lines = code.split('\n');
      let hasStart = false;
      let hasEnd = false;
      let braceBalance = 0;
      let parenBalance = 0;

      lines.forEach((line, index) => {
        const trimmed = line.trim();
        
        // @startuml/@enduml 검사
        if (trimmed.startsWith('@startuml')) hasStart = true;
        if (trimmed.startsWith('@enduml')) hasEnd = true;
        
        // 괄호 균형 검사
        const openBraces = (line.match(/\{/g) || []).length;
        const closeBraces = (line.match(/\}/g) || []).length;
        const openParens = (line.match(/\(/g) || []).length;
        const closeParens = (line.match(/\)/g) || []).length;
        
        braceBalance += openBraces - closeBraces;
        parenBalance += openParens - closeParens;
        
        // 잘못된 화살표 패턴 검사
        if (trimmed.match(/[<>]-[<>]/) && !trimmed.match(/(->|<-|-->|<--|<->|<-->)/)) {
          errors.push({
            severity: 'warning',
            message: '잘못된 화살표 문법입니다. ->, <-, -->, <-- 등을 사용하세요.',
            startLineNumber: index + 1,
            startColumn: 1,
            endLineNumber: index + 1,
            endColumn: line.length + 1
          });
        }
        
        // 문자열 검사
        const unclosedString = trimmed.match(/^[^"]*"[^"]*$/) || trimmed.match(/^[^']*'[^']*$/);
        if (unclosedString && !trimmed.includes('//') && !trimmed.includes("'")) {
          errors.push({
            severity: 'error',
            message: '닫히지 않은 문자열입니다.',
            startLineNumber: index + 1,
            startColumn: 1,
            endLineNumber: index + 1,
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
          message: `중괄호가 ${braceBalance > 0 ? '열린' : '닫힌'} 상태입니다. ${Math.abs(braceBalance)}개의 ${braceBalance > 0 ? '}' : '{'} 이/가 필요합니다.`,
          startLineNumber: 1,
          startColumn: 1,
          endLineNumber: 1,
          endColumn: 1
        });
      }

      if (parenBalance !== 0) {
        errors.push({
          severity: 'warning',
          message: `소괄호가 ${parenBalance > 0 ? '열린' : '닫힌'} 상태입니다.`,
          startLineNumber: 1,
          startColumn: 1,
          endLineNumber: 1,
          endColumn: 1
        });
      }

      setValidationErrors(errors);
      onValidationChange?.(errors);

      // Monaco 에디터에 마커 설정
      if (editorRef.current) {
        const monaco = editorRef.current.getModel();
        if (monaco) {
          // @ts-ignore
          editorRef.current.getModel().deltaDecorations([], errors.map(error => ({
            range: {
              startLineNumber: error.startLineNumber,
              startColumn: error.startColumn,
              endLineNumber: error.endLineNumber,
              endColumn: error.endColumn
            },
            options: {
              isWholeLine: false,
              className: error.severity === 'error' ? 'editor-error-line' : 'editor-warning-line',
              glyphMarginClassName: error.severity === 'error' ? 'editor-error-glyph' : 'editor-warning-glyph',
              hoverMessage: { value: error.message }
            }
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

  const handleSettingsChange = useCallback((newSettings) => {
    setEditorSettings(prev => ({ ...prev, ...newSettings }));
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

  // 단축키 도움말
  const shortcuts = [
    { key: 'Ctrl+S', description: '저장' },
    { key: 'Ctrl+D', description: '문서 포맷팅' },
    { key: 'Ctrl+F', description: '찾기' },
    { key: 'Ctrl+H', description: '찾기 및 바꾸기' },
    { key: 'Ctrl+Z', description: '실행 취소' },
    { key: 'Ctrl+Y', description: '다시 실행' },
    { key: 'F11', description: '전체화면' }
  ];

  return (
    <div className={`code-editor ${isFullscreen ? 'fullscreen' : ''}`}>
      <div className="editor-header">
        <div className="editor-title">
          <FileText size={16} />
          <span>{currentFile ? currentFile.name : 'Untitled.puml'}</span>
          {validationErrors.length > 0 && (
            <div className="validation-status">
              {validationErrors.some(e => e.severity === 'error') ? (
                <AlertCircle size={16} className="error-icon" title={`${validationErrors.filter(e => e.severity === 'error').length}개의 오류`} />
              ) : (
                <AlertCircle size={16} className="warning-icon" title={`${validationErrors.filter(e => e.severity === 'warning').length}개의 경고`} />
              )}
            </div>
          )}
          {isValidating && (
            <div className="validating-spinner" title="검증 중...">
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
                <div className="validation-icon">
                  {error.severity === 'error' ? (
                    <AlertCircle size={14} />
                  ) : (
                    <AlertCircle size={14} />
                  )}
                </div>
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
            cursorStyle: 'line',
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
            foldingStrategy: 'indentation',
            showFoldingControls: 'always',
            unfoldOnClickAfterEndOfLine: true,
            selectionHighlight: true,
            occurrencesHighlight: true,
            renderWhitespace: 'selection',
            renderControlCharacters: true,
            fontLigatures: true,
            smoothScrolling: true,
            mouseWheelScrollSensitivity: 1,
            fastScrollSensitivity: 5,
            scrollbar: {
              vertical: 'auto',
              horizontal: 'auto',
              useShadows: false,
              verticalHasArrows: true,
              horizontalHasArrows: true,
              verticalScrollbarSize: 18,
              horizontalScrollbarSize: 18
            }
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
          {validationErrors.length > 0 && (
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
          )}
          {validationErrors.length === 0 && !isValidating && (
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
