import { useState, useEffect, useCallback, useRef } from 'react';
import { aiAPI, aiHelpers } from '../services/aiApi';

/**
 * 실시간 AI 협업 Hook
 * 
 * 기능:
 * - 실시간 코드 변경 감지
 * - AI 제안 자동 업데이트
 * - 코드 완성 및 자동 수정
 * - 실시간 피드백 제공
 */
const useRealTimeAICollaboration = ({
  currentCode = '',
  onCodeUpdate,
  isAIAvailable = false,
  debounceMs = 1500,
  maxSuggestions = 3
}) => {
  const [isCollaborating, setIsCollaborating] = useState(false);
  const [suggestions, setSuggestions] = useState([]);
  const [feedback, setFeedback] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [completions, setCompletions] = useState([]);
  const [currentCursor, setCurrentCursor] = useState({ line: 0, column: 0 });
  
  const lastAnalysisRef = useRef('');
  const analysisTimeoutRef = useRef(null);
  const collaborationModeRef = useRef(false);

  // 실시간 협업 모드 토글
  const toggleCollaboration = useCallback(() => {
    const newMode = !isCollaborating;
    setIsCollaborating(newMode);
    collaborationModeRef.current = newMode;
    
    if (newMode && isAIAvailable && currentCode.trim()) {
      // 협업 모드 시작 시 즉시 분석
      performRealTimeAnalysis(currentCode);
    } else if (!newMode) {
      // 협업 모드 종료 시 정리
      setSuggestions([]);
      setFeedback(null);
      setCompletions([]);
      if (analysisTimeoutRef.current) {
        clearTimeout(analysisTimeoutRef.current);
      }
    }
  }, [isCollaborating, isAIAvailable, currentCode]);

  // 실시간 AI 분석 수행
  const performRealTimeAnalysis = useCallback(async (code) => {
    if (!code.trim() || !isAIAvailable || !collaborationModeRef.current) return;

    // 이전 분석과 같은 코드면 skip
    if (lastAnalysisRef.current === code) return;
    
    setIsAnalyzing(true);
    lastAnalysisRef.current = code;

    try {
      // AI 실시간 분석 요청
      const analysisRequest = await aiAPI.submitRequest(
        'realtime_analysis',
        '이 PlantUML 코드를 실시간으로 분석하고 즉각적인 개선 제안을 해주세요.',
        code,
        {
          analysis_type: 'realtime',
          include_suggestions: true,
          include_completions: true,
          include_feedback: true,
          max_suggestions: maxSuggestions,
          context: 'live_editing'
        }
      );

      if (analysisRequest?.request_id) {
        const result = await aiAPI.pollForResponse(analysisRequest.request_id, 3000); // 3초 타임아웃
        
        if (result && collaborationModeRef.current) {
          processRealTimeResult(result, code);
        }
      }
    } catch (error) {
      console.warn('실시간 AI 분석 실패:', error);
      // 오류 시에도 오프라인 분석 제공
      if (collaborationModeRef.current) {
        const offlineResult = performOfflineRealTimeAnalysis(code);
        processRealTimeResult(offlineResult, code);
      }
    } finally {
      setIsAnalyzing(false);
    }
  }, [isAIAvailable, maxSuggestions]);

  // 오프라인 실시간 분석
  const performOfflineRealTimeAnalysis = useCallback((code) => {
    const lines = code.split('\n');
    const currentLine = lines[currentCursor.line] || '';
    
    // 간단한 실시간 제안
    const suggestions = [];
    
    // 문법 완성 제안
    if (currentLine.includes('->') && !currentLine.includes(':')) {
      suggestions.push({
        id: 'add_message',
        type: 'completion',
        title: '메시지 추가',
        description: '화살표 뒤에 메시지를 추가하세요',
        action: 'append',
        content: ': 메시지'
      });
    }
    
    // 구조 개선 제안
    if (lines.length > 5 && !code.includes('note')) {
      suggestions.push({
        id: 'add_notes',
        type: 'enhancement',
        title: '설명 노트 추가',
        description: '다이어그램에 설명 노트를 추가하면 이해도가 높아집니다',
        action: 'insert',
        content: '\nnote right: 설명을 여기에 추가하세요'
      });
    }
    
    // 스타일 제안
    if (code.includes('class') && !code.includes('skinparam')) {
      suggestions.push({
        id: 'add_styling',
        type: 'styling',
        title: '스타일링 추가',
        description: '클래스 다이어그램에 색상을 추가해보세요',
        action: 'prepend',
        content: 'skinparam class {\n  BackgroundColor lightblue\n}\n\n'
      });
    }

    return {
      suggestions: suggestions.slice(0, maxSuggestions),
      feedback: {
        type: 'info',
        message: '오프라인 모드: 기본 실시간 제안을 제공합니다'
      },
      completions: []
    };
  }, [currentCursor, maxSuggestions]);

  // 실시간 결과 처리
  const processRealTimeResult = useCallback((result, code) => {
    try {
      const content = result.content || result;
      
      // 제안 추출
      const suggestions = extractRealTimeSuggestions(content);
      setSuggestions(suggestions);
      
      // 피드백 추출
      const feedback = extractRealTimeFeedback(content);
      setFeedback(feedback);
      
      // 자동 완성 추출
      const completions = extractCompletions(content, code);
      setCompletions(completions);
      
    } catch (error) {
      console.error('실시간 결과 처리 실패:', error);
    }
  }, []);

  // 실시간 제안 추출
  const extractRealTimeSuggestions = useCallback((content) => {
    const suggestions = [];
    
    // AI 응답에서 제안 추출 (간단한 패턴 매칭)
    const suggestionPatterns = [
      /(?:제안|추천|개선).*?:\s*(.+?)(?=\n|$)/gi,
      /\*\s*(.+?)(?=\n\*|\n|$)/gi,
      /-\s*(.+?)(?=\n-|\n|$)/gi
    ];

    suggestionPatterns.forEach(pattern => {
      let match;
      while ((match = pattern.exec(content)) !== null && suggestions.length < maxSuggestions) {
        const suggestionText = match[1].trim();
        if (suggestionText.length > 10) {
          suggestions.push({
            id: `realtime_${suggestions.length + 1}`,
            type: 'realtime',
            title: generateSuggestionTitle(suggestionText),
            description: suggestionText,
            priority: 'medium',
            action: 'suggestion'
          });
        }
      }
    });

    return suggestions;
  }, [maxSuggestions]);

  // 실시간 피드백 추출
  const extractRealTimeFeedback = useCallback((content) => {
    // 긍정적 피드백 패턴
    if (/좋[은습]|훌륭|우수|완벽/i.test(content)) {
      return {
        type: 'positive',
        message: '잘 작성되고 있습니다! 계속 진행하세요.'
      };
    }
    
    // 주의 필요 패턴
    if (/주의|경고|문제|오류/i.test(content)) {
      return {
        type: 'warning',
        message: '일부 개선이 필요할 수 있습니다.'
      };
    }
    
    // 기본 피드백
    return {
      type: 'info',
      message: 'AI가 실시간으로 분석하고 있습니다.'
    };
  }, []);

  // 자동 완성 추출
  const extractCompletions = useCallback((content, code) => {
    const completions = [];
    
    // PlantUML 문법 기반 자동 완성
    const lastLine = code.split('\n').pop() || '';
    
    if (lastLine.includes('participant')) {
      completions.push({
        text: ' as P',
        description: 'participant 별칭 추가'
      });
    }
    
    if (lastLine.includes('->')) {
      completions.push({
        text: ': message',
        description: '메시지 추가'
      });
    }
    
    return completions;
  }, []);

  // 제안 제목 생성
  const generateSuggestionTitle = useCallback((text) => {
    const firstSentence = text.split(/[.!?]/)[0];
    return firstSentence.length > 40 ? 
      firstSentence.substring(0, 37) + '...' : 
      firstSentence;
  }, []);

  // 제안 적용
  const applySuggestion = useCallback(async (suggestion) => {
    if (!onCodeUpdate) return;

    try {
      if (suggestion.action === 'suggestion' && isAIAvailable) {
        // AI에게 제안 적용 요청
        const improveRequest = await aiAPI.submitRequest(
          'apply_realtime_suggestion',
          `다음 실시간 제안을 적용해주세요: ${suggestion.description}`,
          currentCode,
          { 
            suggestion_id: suggestion.id,
            suggestion_type: suggestion.type,
            realtime: true
          }
        );

        if (improveRequest?.request_id) {
          const result = await aiAPI.pollForResponse(improveRequest.request_id, 5000);
          const improvedCode = aiHelpers.extractPlantUMLCode(result.content || result);
          
          if (improvedCode) {
            onCodeUpdate(improvedCode);
          }
        }
      } else {
        // 로컬 제안 적용
        let newCode = currentCode;
        
        switch (suggestion.action) {
          case 'append':
            newCode = currentCode + suggestion.content;
            break;
          case 'prepend':
            newCode = suggestion.content + currentCode;
            break;
          case 'insert':
            // 현재 커서 위치에 삽입
            const lines = currentCode.split('\n');
            lines.splice(currentCursor.line + 1, 0, suggestion.content);
            newCode = lines.join('\n');
            break;
          default:
            return;
        }
        
        onCodeUpdate(newCode);
      }
    } catch (error) {
      console.error('제안 적용 실패:', error);
    }
  }, [currentCode, onCodeUpdate, isAIAvailable, currentCursor]);

  // 커서 위치 업데이트
  const updateCursor = useCallback((line, column) => {
    setCurrentCursor({ line, column });
  }, []);

  // 코드 변경 감지 및 실시간 분석 트리거
  useEffect(() => {
    if (!isCollaborating || !isAIAvailable || !currentCode.trim()) return;

    // 디바운싱으로 실시간 분석 실행
    if (analysisTimeoutRef.current) {
      clearTimeout(analysisTimeoutRef.current);
    }

    analysisTimeoutRef.current = setTimeout(() => {
      performRealTimeAnalysis(currentCode);
    }, debounceMs);

    return () => {
      if (analysisTimeoutRef.current) {
        clearTimeout(analysisTimeoutRef.current);
      }
    };
  }, [currentCode, isCollaborating, isAIAvailable, debounceMs, performRealTimeAnalysis]);

  // 정리
  useEffect(() => {
    return () => {
      if (analysisTimeoutRef.current) {
        clearTimeout(analysisTimeoutRef.current);
      }
    };
  }, []);

  return {
    // 상태
    isCollaborating,
    isAnalyzing,
    suggestions,
    feedback,
    completions,
    currentCursor,
    
    // 액션
    toggleCollaboration,
    applySuggestion,
    updateCursor,
    
    // 유틸리티
    hasActiveSuggestions: suggestions.length > 0,
    hasFeedback: feedback !== null,
    hasCompletions: completions.length > 0
  };
};

export default useRealTimeAICollaboration;
