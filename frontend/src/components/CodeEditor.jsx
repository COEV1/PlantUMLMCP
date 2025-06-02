import React, { useEffect, useRef } from 'react';
import Editor from '@monaco-editor/react';

const CodeEditor = ({ code, onChange, theme, currentFile }) => {
  const editorRef = useRef(null);

  const handleEditorDidMount = (editor, monaco) => {
    editorRef.current = editor;
    
    // PlantUML 언어 정의 (기본적인 지원)
    monaco.languages.register({ id: 'plantuml' });
    
    monaco.languages.setMonarchTokensProvider('plantuml', {
      tokenizer: {
        root: [
          [/@startuml|@enduml/, 'keyword'],
          [/participant|actor|boundary|control|entity|database/, 'type'],
          [/->|-->|<-|<--|>>|<</, 'operator'],
          [/class|interface|abstract|enum/, 'keyword'],
          [/note|title|header|footer/, 'comment'],
          [/\+|\-|\#|\~/, 'modifier'],
          [/".*?"/, 'string'],
          [/'.*?'/, 'string'],
          [/\/\/.*$/, 'comment'],
        ]
      }
    });

    // 자동완성 제공
    monaco.languages.registerCompletionItemProvider('plantuml', {
      provideCompletionItems: () => {
        return {
          suggestions: [
            {
              label: '@startuml',
              kind: monaco.languages.CompletionItemKind.Snippet,
              insertText: '@startuml\n$1\n@enduml',
              insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet
            },
            {
              label: 'participant',
              kind: monaco.languages.CompletionItemKind.Keyword,
              insertText: 'participant $1'
            },
            {
              label: 'class',
              kind: monaco.languages.CompletionItemKind.Keyword,
              insertText: 'class $1 {\n  $2\n}'
            }
          ]
        };
      }
    });
  };

  const handleEditorChange = (value) => {
    onChange(value || '');
  };

  return (
    <div className="code-editor">
      <div className="editor-header">
        <span className="editor-title">
          {currentFile ? currentFile.name : 'Untitled.puml'}
        </span>
      </div>
      
      <div className="editor-container">
        <Editor
          height="100%"
          language="plantuml"
          value={code}
          onChange={handleEditorChange}
          onMount={handleEditorDidMount}
          theme={theme === 'dark' ? 'vs-dark' : 'vs-light'}
          options={{
            minimap: { enabled: false },
            fontSize: 14,
            lineNumbers: 'on',
            roundedSelection: false,
            scrollBeyondLastLine: false,
            readOnly: false,
            cursorStyle: 'line',
            automaticLayout: true,
            wordWrap: 'on',
            tabSize: 2,
            insertSpaces: true
          }}
        />
      </div>
    </div>
  );
};

export default CodeEditor;
