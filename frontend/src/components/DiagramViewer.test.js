import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import DiagramViewer from '../src/components/DiagramViewer';
import { plantUMLAPI } from '../src/services/api';

// API 모킹
jest.mock('../src/services/api', () => ({
  plantUMLAPI: {
    render: jest.fn()
  }
}));

// ResizeObserver 모킹
global.ResizeObserver = jest.fn().mockImplementation(() => ({
  observe: jest.fn(),
  unobserve: jest.fn(),
  disconnect: jest.fn(),
}));

describe('DiagramViewer Component', () => {
  const defaultProps = {
    plantUMLCode: '@startuml\nAlice -> Bob: Hello\n@enduml',
    theme: 'light',
    validationErrors: [],
    isOnline: true,
    currentFile: { name: 'test.puml' }
  };

  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders diagram viewer with header', () => {
    render(<DiagramViewer {...defaultProps} />);
    
    expect(screen.getByText('Preview')).toBeInTheDocument();
    expect(screen.getByTitle('다시 렌더링 (F5)')).toBeInTheDocument();
  });

  test('shows loading state during rendering', async () => {
    plantUMLAPI.render.mockImplementation(() => 
      new Promise(resolve => setTimeout(() => resolve({ data: { data: '<svg></svg>' } }), 100))
    );
    
    render(<DiagramViewer {...defaultProps} />);
    
    await waitFor(() => {
      expect(screen.getByText('다이어그램 렌더링 중...')).toBeInTheDocument();
    });
  });

  test('displays diagram when rendering succeeds', async () => {
    const mockSvg = '<svg><rect width="100" height="100" /></svg>';
    plantUMLAPI.render.mockResolvedValue({
      data: { data: mockSvg, metadata: { width: 100, height: 100 } }
    });
    
    render(<DiagramViewer {...defaultProps} />);
    
    await waitFor(() => {
      expect(document.querySelector('.diagram-svg')).toBeInTheDocument();
    });
  });

  test('shows error state when rendering fails', async () => {
    plantUMLAPI.render.mockRejectedValue(new Error('Rendering failed'));
    
    render(<DiagramViewer {...defaultProps} />);
    
    await waitFor(() => {
      expect(screen.getByText('렌더링 실패')).toBeInTheDocument();
      expect(screen.getByText('다시 시도')).toBeInTheDocument();
    });
  });

  test('handles validation errors', () => {
    const validationErrors = [
      { severity: 'error', message: 'Syntax error', startLineNumber: 1 }
    ];
    
    render(<DiagramViewer {...defaultProps} validationErrors={validationErrors} />);
    
    expect(screen.getByText('렌더링 문제 1개')).toBeInTheDocument();
    expect(screen.getByText('Syntax error')).toBeInTheDocument();
  });

  test('toggles auto render mode', () => {
    render(<DiagramViewer {...defaultProps} />);
    
    const autoRenderBtn = screen.getByTitle(/자동 렌더링/);
    expect(autoRenderBtn).toHaveClass('active');
    
    fireEvent.click(autoRenderBtn);
    expect(autoRenderBtn).not.toHaveClass('active');
  });

  test('handles zoom controls', () => {
    render(<DiagramViewer {...defaultProps} />);
    
    const zoomInBtn = screen.getByTitle('확대 (Ctrl++)');
    const zoomOutBtn = screen.getByTitle('축소 (Ctrl+-)');
    const zoomLevel = screen.getByText('100%');
    
    expect(zoomLevel).toBeInTheDocument();
    
    fireEvent.click(zoomInBtn);
    expect(screen.getByText('125%')).toBeInTheDocument();
    
    fireEvent.click(zoomOutBtn);
    expect(screen.getByText('100%')).toBeInTheDocument();
  });

  test('handles format selection', () => {
    render(<DiagramViewer {...defaultProps} />);
    
    const formatSelect = screen.getByDisplayValue('SVG');
    fireEvent.change(formatSelect, { target: { value: 'png' } });
    
    expect(formatSelect.value).toBe('png');
  });

  test('shows offline state correctly', () => {
    render(<DiagramViewer {...defaultProps} isOnline={false} />);
    
    expect(screen.getByText('오프라인')).toBeInTheDocument();
  });

  test('handles manual render button click', async () => {
    plantUMLAPI.render.mockResolvedValue({
      data: { data: '<svg></svg>' }
    });
    
    render(<DiagramViewer {...defaultProps} />);
    
    const manualRenderBtn = screen.getByTitle('다시 렌더링 (F5)');
    fireEvent.click(manualRenderBtn);
    
    await waitFor(() => {
      expect(plantUMLAPI.render).toHaveBeenCalled();
    });
  });

  test('toggles fullscreen mode', () => {
    render(<DiagramViewer {...defaultProps} />);
    
    const fullscreenBtn = screen.getByTitle('전체화면');
    fireEvent.click(fullscreenBtn);
    
    const viewer = screen.getByText('Preview').closest('.diagram-viewer');
    expect(viewer).toHaveClass('fullscreen');
  });

  test('shows empty state when no code provided', () => {
    render(<DiagramViewer {...defaultProps} plantUMLCode="" />);
    
    expect(screen.getByText('다이어그램 미리보기')).toBeInTheDocument();
    expect(screen.getByText(/PlantUML 코드를 작성하면/)).toBeInTheDocument();
  });

  test('handles retry button in error state', async () => {
    plantUMLAPI.render.mockRejectedValueOnce(new Error('Network error'))
                    .mockResolvedValueOnce({ data: { data: '<svg></svg>' } });
    
    render(<DiagramViewer {...defaultProps} />);
    
    await waitFor(() => {
      expect(screen.getByText('다시 시도')).toBeInTheDocument();
    });
    
    fireEvent.click(screen.getByText('다시 시도'));
    
    await waitFor(() => {
      expect(plantUMLAPI.render).toHaveBeenCalledTimes(2);
    });
  });

  test('displays render statistics', async () => {
    plantUMLAPI.render.mockResolvedValue({
      data: { data: '<svg></svg>' }
    });
    
    render(<DiagramViewer {...defaultProps} />);
    
    await waitFor(() => {
      expect(screen.getByText(/렌더링 \d+회/)).toBeInTheDocument();
    });
  });

  test('handles keyboard shortcuts', () => {
    render(<DiagramViewer {...defaultProps} />);
    
    // Zoom in with Ctrl++
    fireEvent.keyDown(window, { key: '+', ctrlKey: true });
    expect(screen.getByText('125%')).toBeInTheDocument();
    
    // Reset zoom with Ctrl+0
    fireEvent.keyDown(window, { key: '0', ctrlKey: true });
    expect(screen.getByText('100%')).toBeInTheDocument();
  });
});
