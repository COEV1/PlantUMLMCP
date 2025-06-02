import React, { useState, useEffect, useCallback } from 'react';
import { ZoomIn, ZoomOut, Download, RefreshCw } from 'lucide-react';
import apiClient from '../services/apiClient';

const DiagramViewer = ({ plantUMLCode }) => {
  const [diagramSvg, setDiagramSvg] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [zoom, setZoom] = useState(100);

  // PlantUML 코드가 변경될 때 다이어그램 렌더링
  useEffect(() => {
    if (plantUMLCode.trim()) {
      renderDiagram();
    }
  }, [plantUMLCode, renderDiagram]);

  const renderDiagram = useCallback(async () => {
    setLoading(true);
    setError(null);
    
    try {
      // 백엔드 API로 렌더링 요청
      const response = await apiClient.renderPlantUML(plantUMLCode);
      setDiagramSvg(response.data.data);
    } catch (err) {
      console.error('다이어그램 렌더링 실패:', err);
      setError('다이어그램을 렌더링할 수 없습니다.');
      
      // 오프라인 모드에서는 기본 메시지 표시
      if (!navigator.onLine) {
        setError('오프라인 모드입니다. 연결 후 다시 시도해주세요.');
      }
    } finally {
      setLoading(false);
    }
  }, [plantUMLCode]);

  const handleZoomIn = () => {
    setZoom(prev => Math.min(prev + 25, 500));
  };

  const handleZoomOut = () => {
    setZoom(prev => Math.max(prev - 25, 25));
  };

  const handleResetZoom = () => {
    setZoom(100);
  };

  const handleDownload = () => {
    // SVG 다운로드 구현
    if (diagramSvg) {
      const blob = new Blob([diagramSvg], { type: 'image/svg+xml' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'diagram.svg';
      a.click();
      URL.revokeObjectURL(url);
    }
  };

  return (
    <div className="diagram-viewer">
      <div className="viewer-header">
        <span className="viewer-title">Preview</span>
        <div className="viewer-controls">
          <button onClick={handleZoomOut} title="축소">
            <ZoomOut size={16} />
          </button>
          <span className="zoom-level">{zoom}%</span>
          <button onClick={handleZoomIn} title="확대">
            <ZoomIn size={16} />
          </button>
          <button onClick={handleResetZoom} title="원본 크기">
            <RefreshCw size={16} />
          </button>
          <button onClick={handleDownload} title="다운로드">
            <Download size={16} />
          </button>
        </div>
      </div>
      
      <div className="viewer-content">
        {loading && (
          <div className="loading">
            <RefreshCw className="spinning" size={24} />
            <span>렌더링 중...</span>
          </div>
        )}
        
        {error && (
          <div className="error">
            <p>{error}</p>
          </div>
        )}
        
        {diagramSvg && !loading && (
          <div 
            className="diagram-container"
            style={{ transform: `scale(${zoom / 100})` }}
            dangerouslySetInnerHTML={{ __html: diagramSvg }}
          />
        )}
        
        {!diagramSvg && !loading && !error && (
          <div className="placeholder">
            <p>PlantUML 코드를 입력하면 다이어그램이 여기에 표시됩니다.</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default DiagramViewer;
