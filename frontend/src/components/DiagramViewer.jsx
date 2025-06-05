import React, { useState, useCallback, useRef, useMemo } from 'react';
import { 
  ZoomIn, ZoomOut, Download, RefreshCw, Maximize2, Minimize2,
  RotateCcw, Move, Fit, Eye, EyeOff, Settings, FileImage,
  AlertTriangle, CheckCircle, Clock
} from 'lucide-react';
import { useRealTimePlantUMLRenderer } from '../hooks/useRealTimeRenderer';
import './DiagramViewer.css';

const DiagramViewer = ({ 
  plantUMLCode, 
  theme, 
  validationErrors = [], 
  isOnline = true,
  currentFile 
}) => {
  const containerRef = useRef(null);
  const diagramRef = useRef(null);
  
  // 뷰어 상태
  const [zoom, setZoom] = useState(100);
  const [panOffset, setPanOffset] = useState({ x: 0, y: 0 });
  const [isDragging, setIsDragging] = useState(false);
  const [dragStart, setDragStart] = useState({ x: 0, y: 0 });
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [autoRender, setAutoRender] = useState(true);
  const [renderFormat, setRenderFormat] = useState('svg');
  const [showGrid, setShowGrid] = useState(false);
  const [renderStats, setRenderStats] = useState({
    totalRenders: 0, averageTime: 0, lastTime: 0
  });
  // 실시간 렌더링 훅 사용
  const {
    diagramData,
    loading,
    error,
    lastRenderTime,
    manualRender
  } = useRealTimePlantUMLRenderer(plantUMLCode, {
    debounceDelay: 500,
    autoRender,
    format: renderFormat,
    validationErrors,
    onRenderStart: () => {
      console.log('렌더링 시작');
    },
    onRenderSuccess: (data, renderTime) => {
      console.log(`렌더링 완료: ${renderTime}ms`);
      setRenderStats(prev => ({
        totalRenders: prev.totalRenders + 1,
        averageTime: Math.round((prev.averageTime * prev.totalRenders + renderTime) / (prev.totalRenders + 1)),
        lastTime: renderTime
      }));
    },
    onRenderError: (error) => {
      console.error('렌더링 실패:', error);
    }
  });

  // 줌 제어
  const handleZoomIn = useCallback(() => {
    setZoom(prev => Math.min(prev + 25, 500));
  }, []);

  const handleZoomOut = useCallback(() => {
    setZoom(prev => Math.max(prev - 25, 25));
  }, []);

  const handleZoomReset = useCallback(() => {
    setZoom(100);
    setPanOffset({ x: 0, y: 0 });
  }, []);

  const handleFitToWindow = useCallback(() => {
    if (containerRef.current && diagramRef.current) {
      const container = containerRef.current.getBoundingClientRect();
      const diagram = diagramRef.current.getBoundingClientRect();
      
      const scaleX = (container.width - 40) / diagram.width;
      const scaleY = (container.height - 40) / diagram.height;
      const scale = Math.min(scaleX, scaleY, 1) * 100;
      
      setZoom(Math.max(scale, 25));
      setPanOffset({ x: 0, y: 0 });
    }
  }, []);

  // 드래그 이벤트 처리
  const handleMouseDown = useCallback((e) => {
    if (e.button === 0) {
      setIsDragging(true);
      setDragStart({ x: e.clientX - panOffset.x, y: e.clientY - panOffset.y });
    }
  }, [panOffset]);

  const handleMouseMove = useCallback((e) => {
    if (isDragging) {
      setPanOffset({
        x: e.clientX - dragStart.x,
        y: e.clientY - dragStart.y
      });
    }
  }, [isDragging, dragStart]);

  const handleMouseUp = useCallback(() => {
    setIsDragging(false);
  }, []);

  // 다운로드 처리
  const handleDownload = useCallback(async (format = renderFormat) => {
    if (!diagramData[format]) {
      await manualRender(format);
      return;
    }
    
    const blob = new Blob([diagramData[format]], {
      type: format === 'svg' ? 'image/svg+xml' : 'image/png'
    });
    
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `diagram_${Date.now()}.${format}`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
  }, [diagramData, renderFormat, manualRender]);

  // 전체화면 토글
  const toggleFullscreen = useCallback(() => {
    setIsFullscreen(prev => !prev);
  }, []);

  // 스타일 계산
  const diagramStyle = useMemo(() => ({
    transform: `translate(${panOffset.x}px, ${panOffset.y}px) scale(${zoom / 100})`,
    transformOrigin: 'center center',
    transition: isDragging ? 'none' : 'transform 0.2s ease',
    cursor: isDragging ? 'grabbing' : 'grab'
  }), [zoom, panOffset, isDragging]);

  // 렌더링 상태 메시지
  const statusMessage = useMemo(() => {
    if (loading) return '렌더링 중...';
    if (error) return `오류: ${error}`;
    if (!plantUMLCode?.trim()) return 'PlantUML 코드를 입력하세요';
    if (validationErrors.some(e => e.severity === 'error')) return '문법 오류가 있습니다';
    if (diagramData.svg || diagramData.png) return '렌더링 완료';
    return '대기 중';
  }, [loading, error, plantUMLCode, validationErrors, diagramData]);

  return (
    <div className={`diagram-viewer ${isFullscreen ? 'fullscreen' : ''}`}>
      {/* 헤더 */}
      <div className="viewer-header">
        <div className="viewer-title">
          <FileImage size={16} />
          <span>다이어그램 뷰어</span>
          <div className="status-indicator">
            {loading && <Clock size={14} className="loading-icon" />}
            {error && <AlertTriangle size={14} className="error-icon" />}
            {!loading && !error && diagramData.svg && (
              <CheckCircle size={14} className="success-icon" />
            )}
            <span className="status-text">{statusMessage}</span>
          </div>
        </div>
        
        <div className="viewer-actions">
          <button onClick={handleZoomOut} title="축소" className="action-btn">
            <ZoomOut size={16} />
          </button>
          <span className="zoom-level">{zoom}%</span>
          <button onClick={handleZoomIn} title="확대" className="action-btn">
            <ZoomIn size={16} />
          </button>
          <button onClick={handleZoomReset} title="원래 크기" className="action-btn">
            <RotateCcw size={16} />
          </button>
          <button onClick={handleFitToWindow} title="창에 맞추기" className="action-btn">
            <Fit size={16} />
          </button>
          <button 
            onClick={() => manualRender()} 
            title="새로고침" 
            className="action-btn"
            disabled={loading}
          >
            <RefreshCw size={16} className={loading ? 'spinning' : ''} />
          </button>
          <button 
            onClick={() => setAutoRender(prev => !prev)} 
            title={autoRender ? '자동 렌더링 끄기' : '자동 렌더링 켜기'}
            className={`action-btn ${autoRender ? 'active' : ''}`}
          >
            {autoRender ? <Eye size={16} /> : <EyeOff size={16} />}
          </button>
          <button onClick={() => handleDownload('svg')} title="SVG 다운로드" className="action-btn">
            <Download size={16} />
          </button>
          <button onClick={toggleFullscreen} title="전체화면" className="action-btn">
            {isFullscreen ? <Minimize2 size={16} /> : <Maximize2 size={16} />}
          </button>
        </div>
      </div>

      {/* 다이어그램 컨테이너 */}
      <div 
        className="diagram-container"
        ref={containerRef}
        onMouseDown={handleMouseDown}
        onMouseMove={handleMouseMove}
        onMouseUp={handleMouseUp}
        onMouseLeave={handleMouseUp}
      >
        {showGrid && <div className="grid-background" />}
        
        {loading && (
          <div className="loading-overlay">
            <RefreshCw size={32} className="spinning" />
            <span>렌더링 중...</span>
          </div>
        )}
        
        {error && (
          <div className="error-overlay">
            <AlertTriangle size={32} />
            <span>{error}</span>
            <button onClick={() => manualRender()} className="retry-btn">
              다시 시도
            </button>
          </div>
        )}
        
        {!loading && !error && (diagramData.svg || diagramData.png) && (
          <div 
            className="diagram-content" 
            ref={diagramRef}
            style={diagramStyle}
            dangerouslySetInnerHTML={{ 
              __html: diagramData[renderFormat] || diagramData.svg 
            }}
          />
        )}
        
        {!loading && !error && !diagramData.svg && !diagramData.png && plantUMLCode?.trim() && (
          <div className="empty-state">
            <FileImage size={64} />
            <span>다이어그램을 생성하려면 유효한 PlantUML 코드를 입력하세요</span>
          </div>
        )}
      </div>

      {/* 상태바 */}
      <div className="viewer-status-bar">
        <div className="status-left">
          <span>포맷: {renderFormat.toUpperCase()}</span>
          {lastRenderTime && (
            <span>• 마지막 렌더링: {new Date(lastRenderTime).toLocaleTimeString()}</span>
          )}
        </div>
        <div className="status-right">
          <span>렌더링: {renderStats.totalRenders}회</span>
          {renderStats.averageTime > 0 && (
            <span>• 평균: {renderStats.averageTime}ms</span>
          )}
          {renderStats.lastTime > 0 && (
            <span>• 최근: {renderStats.lastTime}ms</span>
          )}
        </div>
      </div>
    </div>
  );
};

export default DiagramViewer;
