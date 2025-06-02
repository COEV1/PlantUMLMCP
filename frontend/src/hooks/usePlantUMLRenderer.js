import { useState, useEffect, useCallback } from 'react';
import { debounce } from '../utils/common';
import apiClient from '../services/apiClient';

/**
 * PlantUML 렌더링을 위한 커스텀 훅
 * @param {string} code - PlantUML 코드
 * @param {number} delay - 디바운스 지연 시간 (ms)
 * @returns {Object} - { diagramData, loading, error, refetch }
 */
export const usePlantUMLRenderer = (code, delay = 1000) => {
  const [diagramData, setDiagramData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // 디바운스된 렌더링 함수
  const debouncedRender = useCallback(
    debounce(async (plantUMLCode) => {
      if (!plantUMLCode?.trim()) {
        setDiagramData(null);
        setError(null);
        return;
      }

      setLoading(true);
      setError(null);

      try {
        const response = await apiClient.renderPlantUML(plantUMLCode, 'svg');
        if (response.data.success) {
          setDiagramData(response.data.data);
        } else {
          setError(response.data.error || '렌더링에 실패했습니다.');
        }
      } catch (err) {
        setError(err.message || '렌더링 중 오류가 발생했습니다.');
      } finally {
        setLoading(false);
      }
    }, delay),
    [delay]
  );

  useEffect(() => {
    debouncedRender(code);
  }, [code, debouncedRender]);

  const refetch = () => {
    if (code?.trim()) {
      debouncedRender(code);
    }
  };

  return {
    diagramData,
    loading,
    error,
    refetch
  };
};
