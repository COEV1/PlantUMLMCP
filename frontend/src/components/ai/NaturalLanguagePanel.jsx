import React, { useState, useCallback } from 'react';
import NaturalLanguageInput from './NaturalLanguageInput';
import { AI_REQUEST_TYPES } from './types';
import { aiAPI, aiHelpers } from '../../services/aiApi';
import './NaturalLanguageInput.css';

/**
 * 독립적인 자연어 입력 패널
 * 메인 에디터 영역에서 직접 사용할 수 있는 컴포넌트
 */
const NaturalLanguagePanel = ({
  onPlantUMLGenerated,
  currentCode = '',
  theme = 'light',
  isOnline = true,
  className = ''
}) => {
  const [requestType, setRequestType] = useState(AI_REQUEST_TYPES.GENERATE);
  const [isProcessing, setIsProcessing] = useState(false);
  const [lastResult, setLastResult] = useState(null);
  const [error, setError] = useState(null);

  const handleSendMessage = useCallback(async (content) => {
    if (!content.trim() || isProcessing) return;

    setIsProcessing(true);
    setError(null);

    try {
      // 요청 타입에 따른 컨텍스트 설정
      const context = requestType === AI_REQUEST_TYPES.IMPROVE ||
                     requestType === AI_REQUEST_TYPES.FIX ||
                     requestType === AI_REQUEST_TYPES.EXPLAIN
                     ? currentCode : '';

      // AI 요청 제출
      const result = await aiAPI.submitRequest(requestType, content, context, {
        priority: 'high',
        timeout: 60
      });

      if (result && result.request_id) {
        // 응답 폴링
        const response = await aiAPI.pollForResponse(result.request_id, 1000, 60);
        
        // PlantUML 코드 추출
        const plantUMLCode = aiHelpers.extractPlantUMLCode(response.content || response);
        
        if (plantUMLCode && onPlantUMLGenerated) {
          onPlantUMLGenerated(plantUMLCode);
          setLastResult({
            type: requestType,
            prompt: content,
            result: response.content || response,
            plantUMLCode: plantUMLCode,
            timestamp: new Date()
          });
        }
      }
    } catch (err) {
      console.error('AI 요청 실패:', err);
      setError(err.message || 'AI 요청 처리 중 오류가 발생했습니다.');
    } finally {
      setIsProcessing(false);
    }
  }, [requestType, currentCode, onPlantUMLGenerated, isProcessing]);

  return (
    <div className={`natural-language-panel ${theme} ${className}`}>
      <div className="panel-header">
        <h3>🤖 AI 자연어 입력</h3>
        {!isOnline && (
          <span className="offline-indicator">🔌 오프라인</span>
        )}
      </div>

      {error && (
        <div className="error-message">
          <span className="error-icon">⚠️</span>
          <span>{error}</span>
        </div>
      )}

      {lastResult && (
        <div className="last-result">
          <div className="result-header">
            <span>✅ 마지막 결과</span>
            <span className="result-time">
              {lastResult.timestamp.toLocaleTimeString('ko-KR', { 
                hour: '2-digit', minute: '2-digit' 
              })}
            </span>
          </div>
          <div className="result-prompt">"{lastResult.prompt}"</div>
        </div>
      )}

      <NaturalLanguageInput
        onSendMessage={handleSendMessage}
        requestType={requestType}
        onRequestTypeChange={setRequestType}
        disabled={!isOnline || isProcessing}
        isTyping={isProcessing}
        theme={theme}
        currentCode={currentCode}
      />
    </div>
  );
};

export default NaturalLanguagePanel;
