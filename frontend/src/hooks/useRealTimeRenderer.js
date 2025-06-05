/**
 * 실시간 다이어그램 렌더링 훅
 */
import { useState, useEffect, useCallback, useRef } from 'react';

export const useDebouncedCallback = (callback, delay, deps = []) => {
  const timeoutRef = useRef(null);
  
  const debouncedCallback = useCallback((...args) => {
    if (timeoutRef.current) {
      clearTimeout(timeoutRef.current);
    }
    
    timeoutRef.current = setTimeout(() => {
      callback(...args);
    }, delay);
  }, [callback, delay, ...deps]);
  
  useEffect(() => {
    return () => {
      if (timeoutRef.current) {
        clearTimeout(timeoutRef.current);
      }
    };
  }, []);
  
  return debouncedCallback;
};

export const useRealTimePlantUMLRenderer = (code, options = {}) => {
  const {
    debounceDelay = 500,
    autoRender = true,
    format = 'svg',
    onRenderStart,
    onRenderSuccess,
    onRenderError,
    validationErrors = []
  } = options;
  
  const [diagramData, setDiagramData] = useState({
    svg: '', png: '', metadata: null
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [lastRenderTime, setLastRenderTime] = useState(null);
  const abortControllerRef = useRef(null);
  
  // 렌더링 함수
  const renderDiagram = useCallback(async (plantUMLCode, renderFormat = format) => {
    if (!plantUMLCode?.trim()) {
      setDiagramData({ svg: '', png: '', metadata: null });
      setError(null);
      return;
    }
    
    if (validationErrors.some(err => err.severity === 'error')) {
      return;
    }    
    if (abortControllerRef.current) {
      abortControllerRef.current.abort();
    }
    
    abortControllerRef.current = new AbortController();
    
    try {
      setLoading(true);
      setError(null);
      onRenderStart?.();
      
      const startTime = Date.now();
      
      const response = await fetch('/api/plantuml/render', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code: plantUMLCode, format: renderFormat }),
        signal: abortControllerRef.current.signal
      });
      
      if (!response.ok) {
        throw new Error(`렌더링 실패: ${response.status}`);
      }
      
      const result = await response.json();
      const endTime = Date.now();
      const renderTime = endTime - startTime;
      
      if (result.success) {
        const newDiagramData = {
          svg: renderFormat === 'svg' ? result.diagram : diagramData.svg,
          png: renderFormat === 'png' ? result.diagram : diagramData.png,
          metadata: { format: renderFormat, renderTime, timestamp: endTime }
        };
        
        setDiagramData(newDiagramData);
        setLastRenderTime(endTime);
        onRenderSuccess?.(newDiagramData, renderTime);
      } else {
        throw new Error(result.error || '렌더링 오류');
      }
      
    } catch (error) {
      if (error.name !== 'AbortError') {
        console.error('렌더링 오류:', error);
        setError(error.message);
        onRenderError?.(error);
      }
    } finally {
      setLoading(false);
    }
  }, [format, validationErrors, onRenderStart, onRenderSuccess, onRenderError]);
  
  const debouncedRender = useDebouncedCallback(
    renderDiagram, debounceDelay, [renderDiagram]
  );
  
  useEffect(() => {
    if (autoRender && code?.trim()) {
      debouncedRender(code, format);
    }
  }, [code, format, autoRender, debouncedRender]);
  
  const manualRender = useCallback((renderFormat = format) => {
    if (code?.trim()) {
      renderDiagram(code, renderFormat);
    }
  }, [code, format, renderDiagram]);
  
  return {
    diagramData, loading, error, lastRenderTime, manualRender
  };
};
