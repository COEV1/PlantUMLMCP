import React, { useState, useEffect, useCallback, useRef, useMemo } from 'react';
import { 
  ZoomIn, 
  ZoomOut, 
  Download, 
  RefreshCw, 
  Maximize2, 
  Minimize2,
  RotateCcw,
  Move,
  Fit,
  Eye,
  EyeOff,
  Settings,
  FileImage,
  Printer,
  Copy,
  AlertTriangle,
  CheckCircle,
  Clock
} from 'lucide-react';
import { plantUMLAPI } from '../services/api';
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
  const [diagramData, setDiagramData] = useState({
    svg: '',
    png: '',
    metadata: null
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [lastRenderTime, setLastRenderTime] = useState(null);
  
  // 뷰어 상태
  const [zoom, setZoom] = useState(100);
  const [panOffset, setPanOffset] = useState({ x: 0, y: 0 });
  const [isDragging, setIsDragging] = useState(false);
  const [dragStart, setDragStart] = useState({ x: 0, y: 0 });
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [autoRender, setAutoRender] = useState(true);
  const [renderFormat, setRenderFormat] = useState('svg'); // svg, png
  const [showGrid, setShowGrid] = useState(false);
  const [fitToWindow, setFitToWindow] = useState(true);
  
  // 설정 및 옵션
  const [viewerSettings, setViewerSettings] = useState({
    autoZoomFit: true,
    smoothZoom: true,
    renderDelay: 1000, // 디바운스 지연 시간
    maxZoom: 500,
    minZoom: 10,
    zoomStep: 25,
    showRenderTime: true,
    backgroundType: 'transparent', // transparent, white, grid
    exportQuality: 'high'
  });

  // 렌더링 통계
  const [renderStats, setRenderStats] = useState({
    totalRenders: 0,
    successfulRenders: 0,
    failedRenders: 0,
    averageRenderTime: 0,
    lastError: null
  });

  // 디바운스된 렌더링
  const debouncedRender = useMemo(
    () => {
      let timeoutId;
      return (code) => {
        clearTimeout(timeoutId);
        if (!autoRender) return;
        
        timeoutId = setTimeout(() => {
          renderDiagram(code);
        }, viewerSettings.renderDelay);
      };
    },
    [autoRender, viewerSettings.renderDelay]
  );

  // PlantUML 코드 변경 감지
  useEffect(() => {
    if (plantUMLCode?.trim() && autoRender) {
      debouncedRender(plantUMLCode);
    } else if (!plantUMLCode?.trim()) {
      setDiagramData({ svg: '', png: '', metadata: null });
      setError(null);
    }
  }, [plantUMLCode, debouncedRender, autoRender]);

  // 검증 오류가 있을 때 렌더링 중단
  useEffect(() => {
    const hasErrors = validationErrors.some(e => e.severity === 'error');
    if (hasErrors && autoRender) {
      setError('코드에 오류가 있어 렌더링할 수 없습니다.');
      setDiagramData({ svg: '', png: '', metadata: null });
    }
  }, [validationErrors, autoRender]);

  // 다이어그램 렌더링 함수
  const renderDiagram = useCallback(async (code) => {
    if (!code?.trim() || validationErrors.some(e => e.severity === 'error')) {
      return;
    }

    const startTime = performance.now();
    setLoading(true);
    setError(null);
    
    try {
      setRenderStats(prev => ({ ...prev, totalRenders: prev.totalRenders + 1 }));
      
      if (isOnline) {
        // 온라인 모드: 백엔드 API 사용
        const response = await plantUMLAPI.render(code, renderFormat);
        
        if (response.data) {
          const newDiagramData = {
            svg: renderFormat === 'svg' ? response.data.data : diagramData.svg,
            png: renderFormat === 'png' ? response.data.data : diagramData.png,
            metadata: response.data.metadata || null
          };
          
          setDiagramData(newDiagramData);
          
          // 자동 맞춤 기능
          if (viewerSettings.autoZoomFit && fitToWindow) {
            setTimeout(() => handleFitToWindow(), 100);
          }
          
          const renderTime = performance.now() - startTime;
          setLastRenderTime(renderTime);
          
          setRenderStats(prev => ({
            ...prev,
            successfulRenders: prev.successfulRenders + 1,
            averageRenderTime: (prev.averageRenderTime * (prev.successfulRenders - 1) + renderTime) / prev.successfulRenders
          }));
          
        } else {
          throw new Error('렌더링 결과가 없습니다.');
        }
      } else {
        // 오프라인 모드: 클라이언트 사이드 처리 (제한적)
        throw new Error('오프라인 모드에서는 렌더링을 사용할 수 없습니다.');
      }
      
    } catch (err) {
      console.error('다이어그램 렌더링 실패:', err);
      
      let errorMessage = '다이어그램을 렌더링할 수 없습니다.';
      
      if (!isOnline) {
        errorMessage = '오프라인 모드입니다. 인터넷 연결을 확인해주세요.';
      } else if (err.response?.status === 400) {
        errorMessage = 'PlantUML 문법 오류가 있습니다.';
      } else if (err.response?.status === 500) {
        errorMessage = '서버 오류가 발생했습니다.';
      } else if (err.code === 'ECONNABORTED') {
        errorMessage = '렌더링 시간이 초과되었습니다.';
      }
      
      setError(errorMessage);
      setRenderStats(prev => ({
        ...prev,
        failedRenders: prev.failedRenders + 1,
        lastError: errorMessage
      }));
      
    } finally {
      setLoading(false);
    }
  }, [plantUMLCode, renderFormat, isOnline, validationErrors, viewerSettings, fitToWindow, diagramData]);

  // 수동 렌더링
  const handleManualRender = useCallback(() => {
    if (plantUMLCode?.trim()) {
      renderDiagram(plantUMLCode);
    }
  }, [plantUMLCode, renderDiagram]);

  // 줌 컨트롤
  const handleZoomIn = useCallback(() => {
    setZoom(prev => Math.min(prev + viewerSettings.zoomStep, viewerSettings.maxZoom));
  }, [viewerSettings]);

  const handleZoomOut = useCallback(() => {
    setZoom(prev => Math.max(prev - viewerSettings.zoomStep, viewerSettings.minZoom));
  }, [viewerSettings]);

  const handleResetZoom = useCallback(() => {
    setZoom(100);
    setPanOffset({ x: 0, y: 0 });
  }, []);

  const handleFitToWindow = useCallback(() => {
    if (!diagramRef.current || !containerRef.current) return;
    
    const container = containerRef.current;
    const diagram = diagramRef.current;
    
    const containerRect = container.getBoundingClientRect();
    const diagramRect = diagram.getBoundingClientRect();
    
    if (diagramRect.width > 0 && diagramRect.height > 0) {
      const scaleX = (containerRect.width - 40) / diagramRect.width;
      const scaleY = (containerRect.height - 40) / diagramRect.height;
      const scale = Math.min(scaleX, scaleY, 1) * 100;
      
      setZoom(Math.max(scale, viewerSettings.minZoom));
      setPanOffset({ x: 0, y: 0 });
    }
  }, [viewerSettings.minZoom]);

  // 마우스 이벤트 핸들러
  const handleMouseDown = useCallback((e) => {
    if (e.button === 0) { // 왼쪽 마우스 버튼
      setIsDragging(true);
      setDragStart({
        x: e.clientX - panOffset.x,
        y: e.clientY - panOffset.y
      });
      e.preventDefault();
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

  // 휠 줌
  const handleWheel = useCallback((e) => {
    if (e.ctrlKey || e.metaKey) {
      e.preventDefault();
      const delta = e.deltaY > 0 ? -viewerSettings.zoomStep : viewerSettings.zoomStep;
      setZoom(prev => Math.max(viewerSettings.minZoom, Math.min(viewerSettings.maxZoom, prev + delta)));
    }
  }, [viewerSettings]);

  // 이벤트 리스너 등록
  useEffect(() => {
    const container = containerRef.current;
    if (!container) return;

    container.addEventListener('wheel', handleWheel, { passive: false });
    
    if (isDragging) {
      document.addEventListener('mousemove', handleMouseMove);
      document.addEventListener('mouseup', handleMouseUp);
    }

    return () => {
      container.removeEventListener('wheel', handleWheel);
      document.removeEventListener('mousemove', handleMouseMove);
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, [handleWheel, handleMouseMove, handleMouseUp, isDragging]);

  // 내보내기 기능
  const handleDownload = useCallback(async (format = 'svg', filename) => {
    if (!diagramData.svg && !diagramData.png) return;
    
    try {
      let data, mimeType, extension;
      
      switch (format) {
        case 'svg':
          data = diagramData.svg;
          mimeType = 'image/svg+xml';
          extension = 'svg';
          break;
        case 'png':
          if (diagramData.png) {
            data = diagramData.png;
            mimeType = 'image/png';
            extension = 'png';
          } else {
            // SVG를 PNG로 변환
            data = await convertSvgToPng(diagramData.svg);
            mimeType = 'image/png';
            extension = 'png';
          }
          break;
        case 'pdf':
          data = await convertSvgToPdf(diagramData.svg);
          mimeType = 'application/pdf';
          extension = 'pdf';
          break;
        default:
          throw new Error('지원하지 않는 형식입니다.');
      }
      
      const blob = new Blob([data], { type: mimeType });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = filename || `${currentFile?.name?.replace('.puml', '') || 'diagram'}.${extension}`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      
    } catch (error) {
      console.error('다운로드 실패:', error);
      alert('다운로드에 실패했습니다.');
    }
  }, [diagramData, currentFile]);

  // SVG를 PNG로 변환
  const convertSvgToPng = useCallback((svgData) => {
    return new Promise((resolve, reject) => {
      const canvas = document.createElement('canvas');
      const ctx = canvas.getContext('2d');
      const img = new Image();
      
      img.onload = () => {
        canvas.width = img.width;
        canvas.height = img.height;
        ctx.drawImage(img, 0, 0);
        
        canvas.toBlob((blob) => {
          if (blob) {
            const reader = new FileReader();
            reader.onload = () => resolve(reader.result);
            reader.readAsArrayBuffer(blob);
          } else {
            reject(new Error('PNG 변환 실패'));
          }
        }, 'image/png');
      };
      
      img.onerror = () => reject(new Error('이미지 로드 실패'));
      img.src = 'data:image/svg+xml;base64,' + btoa(svgData);
    });
  }, []);

  // 클립보드 복사
  const handleCopyToClipboard = useCallback(async () => {
    try {
      if (diagramData.svg) {
        await navigator.clipboard.writeText(diagramData.svg);
        // TODO: 토스트 메시지 표시
        console.log('SVG가 클립보드에 복사되었습니다.');
      }
    } catch (error) {
      console.error('클립보드 복사 실패:', error);
    }
  }, [diagramData.svg]);

  // 전체화면 토글
  const toggleFullscreen = useCallback(() => {
    setIsFullscreen(prev => !prev);
  }, []);

  // 키보드 단축키
  useEffect(() => {
    const handleKeyDown = (e) => {
      if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
      
      switch (e.key) {
        case '+':
        case '=':
          if (e.ctrlKey || e.metaKey) {
            e.preventDefault();
            handleZoomIn();
          }
          break;
        case '-':
          if (e.ctrlKey || e.metaKey) {
            e.preventDefault();
            handleZoomOut();
          }
          break;
        case '0':
          if (e.ctrlKey || e.metaKey) {
            e.preventDefault();
            handleResetZoom();
          }
          break;
        case 'F5':
          e.preventDefault();
          handleManualRender();
          break;
        case 'f':
          if (e.ctrlKey || e.metaKey) {
            e.preventDefault();
            handleFitToWindow();
          }
          break;
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [handleZoomIn, handleZoomOut, handleResetZoom, handleManualRender, handleFitToWindow]);

  return (
    <div className={`diagram-viewer ${isFullscreen ? 'fullscreen' : ''} ${theme}`}>
      {/* 뷰어 헤더 */}
      <div className="viewer-header">
        <div className="viewer-title">
          <Eye size={16} />
          <span>Preview</span>
          {loading && <RefreshCw className="spinning" size={14} />}
          {lastRenderTime && viewerSettings.showRenderTime && (
            <span className="render-time" title={`렌더링 시간: ${lastRenderTime.toFixed(0)}ms`}>
              <Clock size={12} />
              {lastRenderTime.toFixed(0)}ms
            </span>
          )}
        </div>
        
        <div className="viewer-controls">
          {/* 자동 렌더링 토글 */}
          <button 
            className={`auto-render-btn ${autoRender ? 'active' : ''}`}
            onClick={() => setAutoRender(!autoRender)}
            title={autoRender ? '자동 렌더링 끄기' : '자동 렌더링 켜기'}
          >
            {autoRender ? <Eye size={16} /> : <EyeOff size={16} />}
          </button>
          
          {/* 수동 렌더링 */}
          <button 
            onClick={handleManualRender}
            disabled={loading}
            title="다시 렌더링 (F5)"
            className="manual-render-btn"
          >
            <RefreshCw className={loading ? 'spinning' : ''} size={16} />
          </button>
          
          {/* 렌더링 형식 선택 */}
          <select 
            value={renderFormat} 
            onChange={(e) => setRenderFormat(e.target.value)}
            className="format-select"
            title="렌더링 형식"
          >
            <option value="svg">SVG</option>
            <option value="png">PNG</option>
          </select>
          
          {/* 줌 컨트롤 */}
          <div className="zoom-controls">
            <button onClick={handleZoomOut} title="축소 (Ctrl+-)">
              <ZoomOut size={16} />
            </button>
            <span className="zoom-level" title="줌 레벨">{zoom}%</span>
            <button onClick={handleZoomIn} title="확대 (Ctrl++)">
              <ZoomIn size={16} />
            </button>
          </div>
          
          {/* 뷰 컨트롤 */}
          <button onClick={handleResetZoom} title="원본 크기 (Ctrl+0)">
            <RotateCcw size={16} />
          </button>
          <button onClick={handleFitToWindow} title="창에 맞춤 (Ctrl+F)">
            <Fit size={16} />
          </button>
          
          {/* 내보내기 드롭다운 */}
          <div className="export-dropdown">
            <button className="export-btn" title="내보내기">
              <Download size={16} />
            </button>
            <div className="export-menu">
              <button onClick={() => handleDownload('svg')}>
                <FileImage size={14} />
                SVG로 저장
              </button>
              <button onClick={() => handleDownload('png')}>
                <FileImage size={14} />
                PNG로 저장
              </button>
              <button onClick={() => handleDownload('pdf')}>
                <FileImage size={14} />
                PDF로 저장
              </button>
              <div className="menu-divider" />
              <button onClick={handleCopyToClipboard}>
                <Copy size={14} />
                클립보드에 복사
              </button>
            </div>
          </div>
          
          {/* 전체화면 */}
          <button onClick={toggleFullscreen} title="전체화면">
            {isFullscreen ? <Minimize2 size={16} /> : <Maximize2 size={16} />}
          </button>
        </div>
      </div>

      {/* 검증 오류 패널 */}
      {validationErrors.length > 0 && (
        <div className="validation-errors">
          <div className="error-header">
            <AlertTriangle size={16} />
            <span>렌더링 문제 {validationErrors.filter(e => e.severity === 'error').length}개</span>
          </div>
          <div className="error-list">
            {validationErrors
              .filter(e => e.severity === 'error')
              .slice(0, 3)
              .map((error, index) => (
                <div key={index} className="error-item">
                  <span className="error-message">{error.message}</span>
                  <span className="error-location">줄 {error.startLineNumber}</span>
                </div>
              ))}
            {validationErrors.filter(e => e.severity === 'error').length > 3 && (
              <div className="error-more">
                +{validationErrors.filter(e => e.severity === 'error').length - 3}개 더...
              </div>
            )}
          </div>
        </div>
      )}
      
      {/* 뷰어 콘텐츠 */}
      <div 
        className="viewer-content"
        ref={containerRef}
        onMouseDown={handleMouseDown}
        style={{ cursor: isDragging ? 'grabbing' : 'grab' }}
      >
        {/* 로딩 상태 */}
        {loading && (
          <div className="loading-overlay">
            <div className="loading-content">
              <RefreshCw className="spinning" size={32} />
              <span>다이어그램 렌더링 중...</span>
              <div className="loading-progress">
                <div className="progress-bar"></div>
              </div>
            </div>
          </div>
        )}
        
        {/* 오류 상태 */}
        {error && !loading && (
          <div className="error-state">
            <AlertTriangle size={48} className="error-icon" />
            <h3>렌더링 실패</h3>
            <p>{error}</p>
            <div className="error-actions">
              <button onClick={handleManualRender} className="retry-btn">
                <RefreshCw size={16} />
                다시 시도
              </button>
              {!isOnline && (
                <div className="offline-notice">
                  <span>오프라인 모드에서는 렌더링이 제한됩니다.</span>
                </div>
              )}
            </div>
          </div>
        )}
        
        {/* 다이어그램 표시 */}
        {(diagramData.svg || diagramData.png) && !loading && !error && (
          <div 
            className="diagram-container"
            ref={diagramRef}
            style={{ 
              transform: `scale(${zoom / 100}) translate(${panOffset.x}px, ${panOffset.y}px)`,
              transformOrigin: 'center center',
              transition: viewerSettings.smoothZoom ? 'transform 0.2s ease' : 'none',
              background: viewerSettings.backgroundType === 'white' ? '#ffffff' : 
                         viewerSettings.backgroundType === 'grid' ? 'url(#grid-pattern)' : 'transparent'
            }}
          >
            {showGrid && (
              <svg className="grid-overlay" style={{ position: 'absolute', top: 0, left: 0 }}>
                <defs>
                  <pattern id="grid-pattern" width="20" height="20" patternUnits="userSpaceOnUse">
                    <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#e0e0e0" strokeWidth="1" opacity="0.3"/>
                  </pattern>
                </defs>
              </svg>
            )}
            
            {renderFormat === 'svg' && diagramData.svg && (
              <div 
                className="diagram-svg"
                dangerouslySetInnerHTML={{ __html: diagramData.svg }}
              />
            )}
            
            {renderFormat === 'png' && diagramData.png && (
              <img 
                src={`data:image/png;base64,${diagramData.png}`}
                alt="PlantUML Diagram"
                className="diagram-png"
              />
            )}
          </div>
        )}
        
        {/* 빈 상태 */}
        {!diagramData.svg && !diagramData.png && !loading && !error && (
          <div className="empty-state">
            <FileImage size={64} className="empty-icon" />
            <h3>다이어그램 미리보기</h3>
            <p>왼쪽 편집기에서 PlantUML 코드를 작성하면</p>
            <p>여기에 다이어그램이 표시됩니다.</p>
            <div className="quick-start">
              <h4>빠른 시작:</h4>
              <code>@startuml<br/>A → B: Hello<br/>@enduml</code>
            </div>
          </div>
        )}
      </div>
      
      {/* 상태바 */}
      <div className="viewer-status">
        <div className="status-left">
          {diagramData.metadata && (
            <>
              <span>{diagramData.metadata.width}×{diagramData.metadata.height}</span>
              <span>•</span>
            </>
          )}
          <span className={`connection-status ${isOnline ? 'online' : 'offline'}`}>
            {isOnline ? '온라인' : '오프라인'}
          </span>
          {renderStats.totalRenders > 0 && (
            <>
              <span>•</span>
              <span title={`성공: ${renderStats.successfulRenders}, 실패: ${renderStats.failedRenders}`}>
                렌더링 {renderStats.totalRenders}회
              </span>
            </>
          )}
        </div>
        
        <div className="status-right">
          <span>{renderFormat.toUpperCase()}</span>
          {zoom !== 100 && <span>{zoom}%</span>}
          {autoRender ? (
            <span className="auto-render-indicator">자동</span>
          ) : (
            <span className="manual-render-indicator">수동</span>
          )}
        </div>
      </div>
    </div>
  );
};

export default DiagramViewer;
