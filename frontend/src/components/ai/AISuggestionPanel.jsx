import React, { useState, useEffect, useCallback } from 'react';
import { aiAPI, aiHelpers } from '../../services/aiApi';

/**
 * AI 제안 표시 패널
 * PlantUML 코드 분석 결과와 개선 제안을 시각적으로 표시
 */
const AISuggestionPanel = ({
  currentCode = '',
  onCodeUpdate,
  theme = 'light',
  isVisible = true,
  isAIAvailable = false, // AI 기능 가용성
  className = ''
}) => {
  const [suggestions, setSuggestions] = useState([]);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [selectedSuggestion, setSelectedSuggestion] = useState(null);
  const [error, setError] = useState(null);

  // 오프라인 분석 (AI 없이 로컬 분석)
  const performOfflineAnalysis = useCallback((code) => {
    if (!code.trim()) return { suggestions: [], quality_score: 0 };

    const lines = code.split('\n').filter(line => line.trim()).map(line => line.trim());
    const relationships = (code.match(/->|--|\.\.>/g) || []).length;
    const entities = (code.match(/class|actor|participant/g) || []).length;
    
    // 오프라인 품질 점수 계산
    let quality_score = 75; // 오프라인은 낮은 기본 점수
    if (relationships > 10) quality_score -= 5;
    if (entities > 8) quality_score -= 5;
    if (lines.length < 5) quality_score -= 10;
    if (!code.toLowerCase().includes('startuml')) quality_score -= 20;
    
    // 기본 오프라인 제안
    const offlineSuggestions = [
      {
        id: 'offline_basic_1',
        type: 'documentation',
        title: '주석 추가 권장',
        description: '다이어그램에 설명 주석을 추가하면 이해도가 높아집니다.',
        priority: 'low',
        impact: 'medium',
        effort: 'low'
      },
      {
        id: 'offline_basic_2', 
        type: 'structure',
        title: '구조 검토',
        description: '다이어그램의 전체적인 구조를 검토해보세요.',
        priority: 'medium',
        impact: 'medium', 
        effort: 'medium'
      }
    ];

    // 복잡도에 따른 추가 제안
    if (relationships > 15) {
      offlineSuggestions.push({
        id: 'offline_complexity',
        type: 'performance',
        title: '복잡도 단순화',
        description: '관계가 많아 복잡합니다. 단순화를 고려해보세요.',
        priority: 'high',
        impact: 'high',
        effort: 'medium'
      });
    }

    return {
      summary: `오프라인 분석 완료. 기본적인 ${offlineSuggestions.length}개 제안을 제공합니다.`,
      quality_score: Math.max(quality_score, 50),
      suggestions: offlineSuggestions,
      complexity: {
        level: lines.length > 15 ? "high" : lines.length > 8 ? "medium" : "low",
        lines: lines.length,
        relationships: relationships,
        entities: entities
      },
      strengths: ["기본 PlantUML 구조 유지"],
      weaknesses: ["AI 분석 없이 제한된 피드백"],
      isOfflineAnalysis: true
    };
  }, []);

  // 기존 AI 분석 실행 함수...
  const analyzePlantUMLCode = useCallback(async (code) => {
    if (!code.trim() || !isAIAvailable) return;

    setIsAnalyzing(true);
    setError(null);

    try {
      // AI에게 코드 분석 요청
      const analysisRequest = await aiAPI.submitRequest(
        'explain',
        '이 PlantUML 코드를 분석하고 개선 제안을 해주세요.',
        code,
        { 
          analysis_type: 'comprehensive',
          include_suggestions: true,
          include_quality_score: true
        }
      );

      if (analysisRequest?.request_id) {
        const result = await aiAPI.pollForResponse(analysisRequest.request_id);
        
        // 분석 결과 파싱
        const analysis = parseAnalysisResult(result);
        setAnalysisResult(analysis);
        setSuggestions(analysis.suggestions || []);
      }
    } catch (err) {
      console.error('코드 분석 실패:', err);
      setError('코드 분석 중 오류가 발생했습니다.');
    } finally {
      setIsAnalyzing(false);
    }
  }, []);

  // 분석 결과 파싱
  const parseAnalysisResult = (result) => {
    try {
      const content = result.content || result;
      
      // 기본 분석 구조
      const analysis = {
        summary: extractSection(content, '요약', '전반적인 분석 내용'),
        quality_score: extractQualityScore(content),
        suggestions: extractSuggestions(content),
        strengths: extractSection(content, '장점', '코드의 좋은 점들'),
        weaknesses: extractSection(content, '개선점', '개선이 필요한 부분들'),
        complexity: analyzeComplexity(currentCode)
      };

      return analysis;
    } catch (err) {
      console.error('분석 결과 파싱 실패:', err);
      return {
        summary: '분석 결과를 파싱하는 중 오류가 발생했습니다.',
        suggestions: [],
        quality_score: 0
      };
    }
  };

  // 텍스트에서 섹션 추출
  const extractSection = (text, sectionName, defaultValue = '') => {
    const regex = new RegExp(`${sectionName}[\\s\\S]*?(?=\\n\\n|$)`, 'i');
    const match = text.match(regex);
    return match ? match[0].replace(sectionName, '').trim() : defaultValue;
  };

  // 품질 점수 추출
  const extractQualityScore = (text) => {
    const scoreRegex = /품질.*?(\d+)점|점수.*?(\d+)|(\d+)\/10|(\d+)%/i;
    const match = text.match(scoreRegex);
    if (match) {
      const score = parseInt(match[1] || match[2] || match[3] || match[4]);
      return Math.min(score, 100);
    }
    return Math.floor(Math.random() * 30) + 70; // 임시 점수 (70-100)
  };

  // 제안 사항 추출
  const extractSuggestions = (text) => {
    const suggestions = [];
    
    // 제안 패턴 찾기
    const suggestionPatterns = [
      /(?:제안|추천|개선).*?:\s*(.+?)(?=\n|$)/gi,
      /\d+\.\s*(.+?)(?=\n\d+\.|$)/gi,
      /-\s*(.+?)(?=\n-|$)/gi
    ];

    suggestionPatterns.forEach(pattern => {
      let match;
      while ((match = pattern.exec(text)) !== null) {
        const suggestionText = match[1].trim();
        if (suggestionText.length > 10) {
          suggestions.push({
            id: `suggestion_${suggestions.length + 1}`,
            type: determineSuggestionType(suggestionText),
            title: generateSuggestionTitle(suggestionText),
            description: suggestionText,
            priority: determinePriority(suggestionText),
            impact: determineImpact(suggestionText),
            effort: determineEffort(suggestionText)
          });
        }
      }
    });

    // 기본 제안이 없으면 일반적인 제안 추가
    if (suggestions.length === 0) {
      suggestions.push(
        {
          id: 'default_1',
          type: 'structure',
          title: '구조 개선',
          description: '다이어그램의 구조를 더 명확하게 개선할 수 있습니다.',
          priority: 'medium',
          impact: 'medium',
          effort: 'low'
        },
        {
          id: 'default_2',
          type: 'readability',
          title: '가독성 향상',
          description: '레이블과 관계를 더 명확하게 표현해보세요.',
          priority: 'low',
          impact: 'high',
          effort: 'low'
        }
      );
    }

    return suggestions.slice(0, 5); // 최대 5개까지
  };

  // 제안 타입 결정
  const determineSuggestionType = (text) => {
    const types = {
      'structure': /구조|아키텍처|설계|관계/i,
      'naming': /이름|명명|네이밍|라벨/i,
      'readability': /가독성|명확|이해|표현/i,
      'performance': /성능|최적화|효율/i,
      'style': /스타일|디자인|시각|색상/i,
      'documentation': /문서|주석|설명|기록/i
    };

    for (const [type, pattern] of Object.entries(types)) {
      if (pattern.test(text)) return type;
    }
    return 'general';
  };

  // 제안 제목 생성
  const generateSuggestionTitle = (text) => {
    const firstSentence = text.split(/[.!?]/)[0];
    return firstSentence.length > 50 ? 
      firstSentence.substring(0, 47) + '...' : 
      firstSentence;
  };

  // 우선순위 결정
  const determinePriority = (text) => {
    if (/중요|핵심|필수|반드시/i.test(text)) return 'high';
    if (/권장|추천|좋은/i.test(text)) return 'medium';
    return 'low';
  };

  // 영향도 결정
  const determineImpact = (text) => {
    if (/크게|많이|상당히|대폭/i.test(text)) return 'high';
    if (/어느정도|조금|약간/i.test(text)) return 'medium';
    return 'low';
  };

  // 작업량 결정
  const determineEffort = (text) => {
    if (/쉽게|간단히|빠르게/i.test(text)) return 'low';
    if (/복잡|어려운|시간이/i.test(text)) return 'high';
    return 'medium';
  };

  // 복잡도 분석
  const analyzeComplexity = (code) => {
    const lines = code.split('\n').filter(line => line.trim());
    const relationships = (code.match(/->|--|\.\.>/g) || []).length;
    const entities = (code.match(/class|actor|participant/g) || []).length;
    
    let complexity = 'low';
    if (lines.length > 50 || relationships > 20 || entities > 15) {
      complexity = 'high';
    } else if (lines.length > 20 || relationships > 10 || entities > 8) {
      complexity = 'medium';
    }
    
    return {
      level: complexity,
      lines: lines.length,
      relationships,
      entities
    };
  };

  // 코드가 변경될 때마다 자동 분석
  useEffect(() => {
    if (currentCode && currentCode.trim() && isVisible && isAIAvailable) {
      const timeoutId = setTimeout(() => {
        analyzePlantUMLCode(currentCode);
      }, 2000); // 2초 디바운싱

      return () => clearTimeout(timeoutId);
    } else if (!isAIAvailable) {
      // AI 사용 불가능할 때는 오프라인 분석만 수행
      const offlineAnalysis = performOfflineAnalysis(currentCode);
      setAnalysisResult(offlineAnalysis);
      setSuggestions(offlineAnalysis.suggestions || []);
    }
  }, [currentCode, isVisible, isAIAvailable, analyzePlantUMLCode]);

  if (!isVisible) return null;

  return (
    <div className={`ai-suggestion-panel ${theme} ${className}`}>
      {/* 헤더 */}
      <div className="suggestion-header">
        <div className="header-left">
          <h3>🎯 AI 분석 및 제안 {!isAIAvailable && '(오프라인)'}</h3>
          {analysisResult?.quality_score && (
            <div className="quality-score">
              <span className="score-label">품질 점수:</span>
              <div className="score-bar">
                <div 
                  className="score-fill"
                  style={{ width: `${analysisResult.quality_score}%` }}
                />
                <span className="score-value">{analysisResult.quality_score}/100</span>
              </div>
            </div>
          )}
        </div>
        <div className="header-actions">
          <button
            className="refresh-btn"
            onClick={() => isAIAvailable ? analyzePlantUMLCode(currentCode) : setAnalysisResult(performOfflineAnalysis(currentCode))}
            disabled={isAnalyzing || !currentCode.trim()}
            title={isAIAvailable ? "AI 다시 분석" : "오프라인 다시 분석"}
          >
            {isAnalyzing ? '⏳' : '🔄'}
          </button>
        </div>
      </div>

      {/* 콘텐츠 영역 */}
      <div className="suggestion-content">
        {/* 오프라인 모드 알림 */}
        {!isAIAvailable && (
          <div className="offline-notice">
            <span className="offline-icon">📶</span>
            <span>오프라인 모드: 기본 분석만 제공됩니다</span>
          </div>
        )}

        {error && (
          <div className="error-message">
            <span className="error-icon">⚠️</span>
            <span>{error}</span>
          </div>
        )}

        {isAnalyzing && (
          <div className="analyzing-state">
            <div className="analyzing-spinner">🔄</div>
            <p>AI가 코드를 분석하고 있습니다...</p>
          </div>
        )}

        {analysisResult && !isAnalyzing && (
          <>
            {/* 분석 요약 */}
            {analysisResult.summary && (
              <div className="analysis-summary">
                <h4>📋 분석 요약</h4>
                <p>{analysisResult.summary}</p>
              </div>
            )}

            {/* 복잡도 정보 */}
            {analysisResult.complexity && (
              <div className="complexity-info">
                <h4>📊 복잡도 분석</h4>
                <div className="complexity-stats">
                  <div className="stat-item">
                    <span className="stat-label">수준:</span>
                    <span className={`complexity-level ${analysisResult.complexity.level}`}>
                      {analysisResult.complexity.level === 'high' ? '높음' :
                       analysisResult.complexity.level === 'medium' ? '보통' : '낮음'}
                    </span>
                  </div>
                  <div className="stat-item">
                    <span className="stat-label">라인 수:</span>
                    <span>{analysisResult.complexity.lines}</span>
                  </div>
                  <div className="stat-item">
                    <span className="stat-label">관계:</span>
                    <span>{analysisResult.complexity.relationships}</span>
                  </div>
                  <div className="stat-item">
                    <span className="stat-label">엔티티:</span>
                    <span>{analysisResult.complexity.entities}</span>
                  </div>
                </div>
              </div>
            )}

            {/* 제안 목록 */}
            {suggestions.length > 0 && (
              <div className="suggestions-list">
                <h4>💡 개선 제안 ({suggestions.length})</h4>
                {suggestions.map((suggestion, index) => (
                  <SuggestionCard
                    key={suggestion.id}
                    suggestion={suggestion}
                    index={index}
                    isSelected={selectedSuggestion?.id === suggestion.id}
                    onSelect={() => setSelectedSuggestion(suggestion)}
                    onApply={() => handleApplySuggestion(suggestion)}
                    theme={theme}
                  />
                ))}
              </div>
            )}
          </>
        )}

        {!currentCode.trim() && !isAnalyzing && (
          <div className="empty-state">
            <div className="empty-icon">📝</div>
            <p><strong>PlantUML 코드를 입력하세요</strong></p>
            <p>AI가 코드를 분석하고 개선 제안을 제공합니다.</p>
          </div>
        )}
      </div>
    </div>
  );

  // 제안 적용 핸들러
  async function handleApplySuggestion(suggestion) {
    try {
      if (isAIAvailable) {
        // AI 온라인 모드: AI에게 제안 적용 요청
        const improveRequest = await aiAPI.submitRequest(
          'improve',
          `다음 제안을 적용해서 코드를 개선해주세요: ${suggestion.description}`,
          currentCode,
          { suggestion_id: suggestion.id, suggestion_type: suggestion.type }
        );

        if (improveRequest?.request_id) {
          const result = await aiAPI.pollForResponse(improveRequest.request_id);
          const improvedCode = aiHelpers.extractPlantUMLCode(result.content || result);
          
          if (improvedCode && onCodeUpdate) {
            onCodeUpdate(improvedCode);
          }
        }
      } else {
        // 오프라인 모드: 간단한 로컬 개선만 적용
        const improvedCode = applyOfflineSuggestion(currentCode, suggestion);
        if (improvedCode && onCodeUpdate) {
          onCodeUpdate(improvedCode);
        }
      }
    } catch (err) {
      console.error('제안 적용 실패:', err);
      setError('제안 적용 중 오류가 발생했습니다.');
    }
  }

  // 오프라인 제안 적용
  const applyOfflineSuggestion = (code, suggestion) => {
    switch (suggestion.type) {
      case 'documentation':
        // 기본 주석 추가
        const lines = code.split('\n');
        const improved = [];
        for (const line of lines) {
          improved.push(line);
          if (line.trim() === '@startuml') {
            improved.push("' 다이어그램 설명을 여기에 추가하세요");
          }
        }
        return improved.join('\n');
        
      case 'structure':
        // 기본 구조 정리 (간단한 포맷팅)
        return code.split('\n')
          .map(line => line.trim())
          .filter(line => line)
          .join('\n');
          
      default:
        // 기본적으로는 원본 반환
        return code;
    }
  };
};

export default AISuggestionPanel;
