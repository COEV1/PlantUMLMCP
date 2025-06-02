import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import CodeEditor from '../src/components/CodeEditor';

// Monaco Editor 모킹
jest.mock('@monaco-editor/react', () => {
  return {
    __esModule: true,
    default: ({ onChange, onMount, value }) => {
      React.useEffect(() => {
        // onMount 콜백 시뮬레이션
        const mockEditor = {
          getValue: () => value,
          setValue: jest.fn(),
          onDidChangeModelContent: jest.fn(),
          addCommand: jest.fn(),
          getAction: jest.fn(() => ({ run: jest.fn() })),
          setPosition: jest.fn(),
          focus: jest.fn(),
          getModel: jest.fn(() => ({
            deltaDecorations: jest.fn()
          }))
        };
        
        const mockMonaco = {
          languages: {
            getLanguages: () => [],
            register: jest.fn(),
            setMonarchTokensProvider: jest.fn(),
            registerCompletionItemProvider: jest.fn(),
            registerDocumentFormattingEditProvider: jest.fn(),
            CompletionItemKind: {
              Snippet: 'snippet',
              Keyword: 'keyword'
            },
            CompletionItemInsertTextRule: {
              InsertAsSnippet: 'snippet'
            }
          },
          KeyMod: {
            CtrlCmd: 'ctrlcmd'
          },
          KeyCode: {
            KeyS: 'keys',
            KeyD: 'keyd'
          }
        };
        
        onMount?.(mockEditor, mockMonaco);
      }, [onMount, value]);
      
      return (
        <div data-testid="monaco-editor">
          <textarea
            data-testid="editor-textarea"
            value={value}
            onChange={(e) => onChange?.(e.target.value)}
          />
        </div>
      );
    }
  };
});

describe('CodeEditor Component', () => {
  const mockOnChange = jest.fn();
  const mockOnSave = jest.fn();
  const mockOnValidationChange = jest.fn();

  const defaultProps = {
    code: '@startuml\nAlice -> Bob: Hello\n@enduml',
    onChange: mockOnChange,
    theme: 'light',
    onSave: mockOnSave,
    onValidationChange: mockOnValidationChange
  };

  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders code editor with header', () => {
    render(<CodeEditor {...defaultProps} />);
    
    expect(screen.getByText('Untitled.puml')).toBeInTheDocument();
    expect(screen.getByTestId('monaco-editor')).toBeInTheDocument();
  });

  test('displays current file name when provided', () => {
    const currentFile = { name: 'test-diagram.puml', content: '@startuml\n@enduml' };
    
    render(<CodeEditor {...defaultProps} currentFile={currentFile} />);
    
    expect(screen.getByText('test-diagram.puml')).toBeInTheDocument();
  });

  test('calls onChange when editor content changes', async () => {
    render(<CodeEditor {...defaultProps} />);
    
    const textarea = screen.getByTestId('editor-textarea');
    fireEvent.change(textarea, { target: { value: '@startuml\nNew content\n@enduml' } });
    
    expect(mockOnChange).toHaveBeenCalledWith('@startuml\nNew content\n@enduml');
  });

  test('shows action buttons in header', () => {
    render(<CodeEditor {...defaultProps} />);
    
    expect(screen.getByTitle(/저장/)).toBeInTheDocument();
    expect(screen.getByTitle(/포맷팅/)).toBeInTheDocument();
    expect(screen.getByTitle(/찾기/)).toBeInTheDocument();
    expect(screen.getByTitle(/설정/)).toBeInTheDocument();
    expect(screen.getByTitle(/전체화면/)).toBeInTheDocument();
  });

  test('calls onSave when save button is clicked', () => {
    render(<CodeEditor {...defaultProps} />);
    
    const saveButton = screen.getByTitle(/저장/);
    fireEvent.click(saveButton);
    
    expect(mockOnSave).toHaveBeenCalled();
  });

  test('toggles fullscreen mode', () => {
    render(<CodeEditor {...defaultProps} />);
    
    const fullscreenButton = screen.getByTitle(/전체화면/);
    fireEvent.click(fullscreenButton);
    
    // 전체화면 모드로 변경되었는지 확인
    const codeEditor = screen.getByTestId('monaco-editor').closest('.code-editor');
    expect(codeEditor).toHaveClass('fullscreen');
  });

  test('disables save button when readOnly', () => {
    render(<CodeEditor {...defaultProps} isReadOnly={true} />);
    
    const saveButton = screen.getByTitle(/저장/);
    expect(saveButton).toBeDisabled();
  });

  test('shows validation errors when present', async () => {
    const codeWithError = 'invalid plantuml code without start tag';
    
    render(<CodeEditor {...defaultProps} code={codeWithError} />);
    
    // 검증 오류가 감지되어야 함
    await waitFor(() => {
      expect(mockOnValidationChange).toHaveBeenCalled();
    });
  });

  test('shows status bar with validation status', () => {
    render(<CodeEditor {...defaultProps} />);
    
    expect(screen.getByText('PlantUML')).toBeInTheDocument();
  });

  test('handles code validation for missing start tag', async () => {
    const invalidCode = 'Alice -> Bob: Hello\n@enduml';
    
    render(<CodeEditor {...defaultProps} code={invalidCode} />);
    
    await waitFor(() => {
      expect(mockOnValidationChange).toHaveBeenCalledWith(
        expect.arrayContaining([
          expect.objectContaining({
            severity: 'error',
            message: expect.stringContaining('@startuml')
          })
        ])
      );
    });
  });

  test('handles code validation for missing end tag', async () => {
    const invalidCode = '@startuml\nAlice -> Bob: Hello';
    
    render(<CodeEditor {...defaultProps} code={invalidCode} />);
    
    await waitFor(() => {
      expect(mockOnValidationChange).toHaveBeenCalledWith(
        expect.arrayContaining([
          expect.objectContaining({
            severity: 'error',
            message: expect.stringContaining('@enduml')
          })
        ])
      );
    });
  });

  test('handles code validation for unbalanced braces', async () => {
    const invalidCode = '@startuml\nclass Test {\n  method()\n@enduml';
    
    render(<CodeEditor {...defaultProps} code={invalidCode} />);
    
    await waitFor(() => {
      expect(mockOnValidationChange).toHaveBeenCalledWith(
        expect.arrayContaining([
          expect.objectContaining({
            severity: 'error',
            message: expect.stringContaining('중괄호')
          })
        ])
      );
    });
  });

  test('shows no validation errors for valid PlantUML code', async () => {
    const validCode = '@startuml\nAlice -> Bob: Hello\nBob --> Alice: Hi\n@enduml';
    
    render(<CodeEditor {...defaultProps} code={validCode} />);
    
    await waitFor(() => {
      expect(mockOnValidationChange).toHaveBeenCalledWith([]);
    });
  });
});
