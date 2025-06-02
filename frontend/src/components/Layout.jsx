import React, { useState, useEffect, useCallback } from 'react';
import { Panel, PanelGroup, PanelResizeHandle } from 'react-resizable-panels';
import './Layout.css';

/**
 * 3-패널 레이아웃 컴포넌트
 * 왼쪽: 파일 탐색기, 가운데: 코드 편집기, 오른쪽: 다이어그램 뷰어
 */
const Layout = ({ 
  leftPanel, 
  centerPanel, 
  rightPanel,
  defaultSizes = { left: 20, center: 50, right: 30 },
  minSizes = { left: 15, center: 30, right: 20 },
  maxSizes = { left: 30, center: 70, right: 50 },
  onLayoutChange
}) => {
  const [panelSizes, setPanelSizes] = useState(defaultSizes);
  const [isLeftPanelCollapsed, setIsLeftPanelCollapsed] = useState(false);
  const [isRightPanelCollapsed, setIsRightPanelCollapsed] = useState(false);

  // 키보드 단축키 처리
  const handleKeyDown = useCallback((event) => {
    const { ctrlKey, metaKey, key } = event;
    const cmdOrCtrl = ctrlKey || metaKey;

    switch (true) {
      case cmdOrCtrl && key === 'b':
        // Ctrl/Cmd + B: 파일 탐색기 토글
        event.preventDefault();
        setIsLeftPanelCollapsed(prev => !prev);
        break;
      case cmdOrCtrl && key === 'd':
        // Ctrl/Cmd + D: 다이어그램 뷰어 토글
        event.preventDefault();
        setIsRightPanelCollapsed(prev => !prev);
        break;
      default:
        break;
    }
  }, []);

  // 키보드 이벤트 리스너 등록
  useEffect(() => {
    window.addEventListener('keydown', handleKeyDown);
    return () => {
      window.removeEventListener('keydown', handleKeyDown);
    };
  }, [handleKeyDown]);
  // 패널 크기 변경 핸들러
  const handlePanelSizeChange = useCallback((sizes) => {
    const newSizes = {
      left: sizes[0],
      center: sizes[1], 
      right: sizes[2]
    };
    setPanelSizes(newSizes);
    onLayoutChange?.(newSizes);
  }, [onLayoutChange]);

  // 패널 토글 효과 적용
  const getEffectiveSizes = () => {
    if (isLeftPanelCollapsed && isRightPanelCollapsed) {
      return { left: 0, center: 100, right: 0 };
    } else if (isLeftPanelCollapsed) {
      return { left: 0, center: 70, right: 30 };
    } else if (isRightPanelCollapsed) {
      return { left: 22, center: 78, right: 0 };
    }
    return panelSizes;
  };

  const effectiveSizes = getEffectiveSizes();

  return (
    <div 
      className="layout-container"
      role="main"
      aria-label="PlantUML 편집 작업 공간"
    >
      <PanelGroup 
        direction="horizontal" 
        className="panel-group"
        onLayout={handlePanelSizeChange}
      >
        {/* 왼쪽 패널 - 파일 탐색기 */}
        {!isLeftPanelCollapsed && (
          <>
            <Panel 
              defaultSize={effectiveSizes.left} 
              minSize={minSizes.left} 
              maxSize={maxSizes.left}
              className="layout-panel left-panel"
              id="file-explorer-panel"
              aria-label="파일 탐색기"
            >
              <div className="panel-content">
                {leftPanel}
              </div>
            </Panel>
            
            <PanelResizeHandle 
              className="panel-resize-handle horizontal"
              aria-label="파일 탐색기 크기 조절"
            />
          </>
        )}
        
        {/* 가운데 패널 - 코드 편집기 */}
        <Panel 
          defaultSize={effectiveSizes.center} 
          minSize={minSizes.center}
          className="layout-panel center-panel"
          id="code-editor-panel"
          aria-label="코드 편집기"
        >
          <div className="panel-content">
            {centerPanel}
          </div>
        </Panel>
        
        {/* 오른쪽 패널 - 다이어그램 뷰어 */}
        {!isRightPanelCollapsed && (
          <>
            <PanelResizeHandle 
              className="panel-resize-handle horizontal"
              aria-label="다이어그램 뷰어 크기 조절"
            />
            
            <Panel 
              defaultSize={effectiveSizes.right} 
              minSize={minSizes.right}
              maxSize={maxSizes.right}
              className="layout-panel right-panel"
              id="diagram-viewer-panel"
              aria-label="다이어그램 뷰어"
            >
              <div className="panel-content">
                {rightPanel}
              </div>
            </Panel>
          </>
        )}
      </PanelGroup>
      
      {/* 숨겨진 패널 접근 버튼 */}
      {(isLeftPanelCollapsed || isRightPanelCollapsed) && (
        <div className="collapsed-panel-controls">
          {isLeftPanelCollapsed && (
            <button
              className="restore-panel-btn left"
              onClick={() => setIsLeftPanelCollapsed(false)}
              aria-label="파일 탐색기 표시 (Ctrl+B)"
              title="파일 탐색기 표시 (Ctrl+B)"
            >
              📁
            </button>
          )}
          {isRightPanelCollapsed && (
            <button
              className="restore-panel-btn right"
              onClick={() => setIsRightPanelCollapsed(false)}
              aria-label="다이어그램 뷰어 표시 (Ctrl+D)"
              title="다이어그램 뷰어 표시 (Ctrl+D)"
            >
              📊
            </button>
          )}
        </div>
      )}
    </div>
  );
};

export default Layout;
