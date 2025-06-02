import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import FileExplorer from '../src/components/FileExplorer';
import { fileSystemAPI } from '../src/services/api';

// API 모킹
jest.mock('../src/services/api', () => ({
  fileSystemAPI: {
    listFiles: jest.fn(),
    createFile: jest.fn(),
    createFolder: jest.fn(),
    deleteItem: jest.fn(),
    uploadFile: jest.fn(),
  }
}));

describe('FileExplorer Component', () => {
  const mockOnFileSelect = jest.fn();
  const mockOnFileCreate = jest.fn();
  const mockOnFileDelete = jest.fn();

  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders file explorer with header', () => {
    render(
      <FileExplorer 
        onFileSelect={mockOnFileSelect}
        onFileCreate={mockOnFileCreate}
        onFileDelete={mockOnFileDelete}
      />
    );
    
    expect(screen.getByText('Files')).toBeInTheDocument();
    expect(screen.getByTitle('새 파일')).toBeInTheDocument();
    expect(screen.getByTitle('파일 업로드')).toBeInTheDocument();
    expect(screen.getByTitle('새로고침')).toBeInTheDocument();
  });

  test('loads and displays default examples when API fails', async () => {
    fileSystemAPI.listFiles.mockRejectedValue(new Error('API Error'));
    
    render(
      <FileExplorer 
        onFileSelect={mockOnFileSelect}
        onFileCreate={mockOnFileCreate}
        onFileDelete={mockOnFileDelete}
      />
    );
    
    await waitFor(() => {
      expect(screen.getByText('Examples')).toBeInTheDocument();
      expect(screen.getByText('My Diagrams')).toBeInTheDocument();
    });
  });

  test('expands and collapses folders on click', async () => {
    fileSystemAPI.listFiles.mockRejectedValue(new Error('API Error'));
    
    render(
      <FileExplorer 
        onFileSelect={mockOnFileSelect}
        onFileCreate={mockOnFileCreate}
        onFileDelete={mockOnFileDelete}
      />
    );
    
    await waitFor(() => {
      expect(screen.getByText('Examples')).toBeInTheDocument();
    });
    
    // 폴더 클릭하여 확장
    const examplesFolder = screen.getByText('Examples');
    fireEvent.click(examplesFolder);
    
    await waitFor(() => {
      expect(screen.getByText('sequence-diagram.puml')).toBeInTheDocument();
      expect(screen.getByText('class-diagram.puml')).toBeInTheDocument();
    });
  });

  test('selects file on click and calls onFileSelect', async () => {
    fileSystemAPI.listFiles.mockRejectedValue(new Error('API Error'));
    
    render(
      <FileExplorer 
        onFileSelect={mockOnFileSelect}
        onFileCreate={mockOnFileCreate}
        onFileDelete={mockOnFileDelete}
      />
    );
    
    await waitFor(() => {
      expect(screen.getByText('Examples')).toBeInTheDocument();
    });
    
    // 폴더 확장
    fireEvent.click(screen.getByText('Examples'));
    
    await waitFor(() => {
      expect(screen.getByText('sequence-diagram.puml')).toBeInTheDocument();
    });
    
    // 파일 선택
    fireEvent.click(screen.getByText('sequence-diagram.puml'));
    
    expect(mockOnFileSelect).toHaveBeenCalledWith(
      expect.objectContaining({
        name: 'sequence-diagram.puml',
        type: 'file'
      })
    );
  });

  test('shows context menu on right click', async () => {
    fileSystemAPI.listFiles.mockRejectedValue(new Error('API Error'));
    
    render(
      <FileExplorer 
        onFileSelect={mockOnFileSelect}
        onFileCreate={mockOnFileCreate}
        onFileDelete={mockOnFileDelete}
      />
    );
    
    await waitFor(() => {
      expect(screen.getByText('Examples')).toBeInTheDocument();
    });
    
    // 폴더에 우클릭
    fireEvent.contextMenu(screen.getByText('Examples'));
    
    await waitFor(() => {
      expect(screen.getByText('새 파일')).toBeInTheDocument();
      expect(screen.getByText('새 폴더')).toBeInTheDocument();
      expect(screen.getByText('이름 변경')).toBeInTheDocument();
      expect(screen.getByText('삭제')).toBeInTheDocument();
    });
  });

  test('creates new file when requested', async () => {
    fileSystemAPI.listFiles.mockRejectedValue(new Error('API Error'));
    
    // prompt 모킹
    global.prompt = jest.fn(() => 'test-file.puml');
    
    render(
      <FileExplorer 
        onFileSelect={mockOnFileSelect}
        onFileCreate={mockOnFileCreate}
        onFileDelete={mockOnFileDelete}
      />
    );
    
    await waitFor(() => {
      expect(screen.getByText('Examples')).toBeInTheDocument();
    });
    
    // 새 파일 버튼 클릭
    fireEvent.click(screen.getByTitle('새 파일'));
    
    expect(global.prompt).toHaveBeenCalledWith(
      '새 파일 이름을 입력하세요:', 
      'new-diagram.puml'
    );
    
    expect(mockOnFileCreate).toHaveBeenCalledWith(
      expect.objectContaining({
        name: 'test-file.puml',
        type: 'file',
        content: '@startuml\n\n@enduml'
      })
    );
  });

  test('handles file upload', async () => {
    fileSystemAPI.listFiles.mockRejectedValue(new Error('API Error'));
    
    render(
      <FileExplorer 
        onFileSelect={mockOnFileSelect}
        onFileCreate={mockOnFileCreate}
        onFileDelete={mockOnFileDelete}
      />
    );
    
    const fileInput = screen.getByDisplayValue('');
    const file = new File(['@startuml\nA -> B\n@enduml'], 'test.puml', {
      type: 'text/plain'
    });
    
    fireEvent.change(fileInput, { target: { files: [file] } });
    
    await waitFor(() => {
      expect(mockOnFileCreate).toHaveBeenCalled();
    });
  });
});
