import React, { useState, useRef, useCallback, useEffect } from 'react';
import { AI_REQUEST_TYPES } from './types';

/**
 * 고급 자연어 입력 컴포넌트
 * 스마트 제안, 템플릿, 실시간 분석 기능 포함
 */
const NaturalLanguageInput = ({
  onSendMessage,
  requestType,
  onRequestTypeChange,
  disabled = false,
  isTyping = false,
  currentCode = '',
  theme = 'light'
}) => {
  const [inputValue, setInputValue] = useState('');
  const [showSuggestions, setShowSuggestions] = useState(false);
  const [showTemplates, setShowTemplates] = useState(false);
  const [currentSuggestions, setCurrentSuggestions] = useState([]);
  const [analyzedIntent, setAnalyzedIntent] = useState(null);
  
  const textareaRef = useRef(null);
  const suggestionsRef = useRef(null);

  // 다이어그램 타입별 예시 템플릿
  const templates = {
    [AI_REQUEST_TYPES.GENERATE]: [
      {
        title: "클래스 다이어그램",
        description: "객체 지향 시스템의 클래스 구조",
        prompt: "사용자(User)와 주문(Order) 클래스 간의 관계를 보여주는 클래스 다이어그램을 만들어주세요."
      },
      {
        title: "시퀀스 다이어그램", 
        description: "시간 순서에 따른 객체 간 상호작용",
        prompt: "사용자 로그인 과정을 보여주는 시퀀스 다이어그램을 만들어주세요."
      },
      {
        title: "유스케이스 다이어그램",
        description: "시스템과 사용자 간의 상호작용",
        prompt: "온라인 쇼핑몰의 유스케이스 다이어그램을 만들어주세요."
      }
    ],
    [AI_REQUEST_TYPES.EXPLAIN]: [
      {
        title: "구조 설명",
        description: "다이어그램의 전체 구조 분석",
        prompt: "이 다이어그램의 전체 구조와 각 요소들의 역할을 자세히 설명해주세요."
      },
      {
        title: "관계 분석", 
        description: "요소 간의 관계와 연결점 설명",
        prompt: "다이어그램에서 각 요소들이 어떻게 연결되어 있는지 설명해주세요."
      }
    ],
    [AI_REQUEST_TYPES.IMPROVE]: [
      {
        title: "구조 개선",
        description: "다이어그램 구조를 더 명확하게",
        prompt: "이 다이어그램의 구조를 더 명확하고 이해하기 쉽게 개선해주세요."
      }
    ],
    [AI_REQUEST_TYPES.FIX]: [
      {
        title: "문법 오류 수정",
        description: "PlantUML 문법 오류 찾기 및 수정", 
        prompt: "이 PlantUML 코드의 문법 오류를 찾아서 수정해주세요."
      }
    ]
  };
  // 입력 내용 기반 실시간 제안
  const generateSuggestions = useCallback((input) => {
    if (!input.trim()) return [];

    const suggestions = [];
    const lowerInput = input.toLowerCase();

    // 키워드 기반 제안
    const keywords = {
      '클래스': ['클래스 다이어그램을 만들어주세요', '상속 관계를 포함한 클래스 구조'],
      '시퀀스': ['시퀀스 다이어그램으로 표현해주세요', '시간 순서대로 상호작용을 보여주세요'],
      '로그인': ['로그인 프로세스를 다이어그램으로', '인증 시퀀스를 보여주세요'],
      '주문': ['주문 처리 과정을 표현해주세요', '주문 시스템의 클래스 구조']
    };

    Object.entries(keywords).forEach(([keyword, suggestionList]) => {
      if (lowerInput.includes(keyword)) {
        suggestions.push(...suggestionList);
      }
    });

    return [...new Set(suggestions)].slice(0, 5); // 중복 제거 및 최대 5개
  }, []);

  // 입력 의도 분석
  const analyzeIntent = useCallback((input) => {
    if (!input.trim()) return null;

    const lowerInput = input.toLowerCase();
    
    // 다이어그램 타입 감지
    const diagramTypes = {
      'class': /클래스|class|객체|상속/,
      'sequence': /시퀀스|sequence|순서|시간/,
      'usecase': /유스케이스|usecase|actor|액터/,
      'activity': /액티비티|activity|프로세스|process/
    };

    let suggestedType = null;
    let confidence = 0;

    Object.entries(diagramTypes).forEach(([type, pattern]) => {
      if (pattern.test(lowerInput)) {
        suggestedType = type;
        confidence = 0.8;
      }
    });

    return suggestedType ? { type: suggestedType, confidence } : null;
  }, []);

  // 입력값 변경 처리
  const handleInputChange = useCallback((e) => {
    const value = e.target.value;
    setInputValue(value);
    
    // 자동 높이 조절
    const textarea = e.target;
    textarea.style.height = 'auto';
    textarea.style.height = Math.min(textarea.scrollHeight, 200) + 'px';

    // 실시간 제안 생성
    const suggestions = generateSuggestions(value);
    setCurrentSuggestions(suggestions);
    setShowSuggestions(suggestions.length > 0 && value.length > 2);

    // 의도 분석
    const intent = analyzeIntent(value);
    setAnalyzedIntent(intent);
  }, [generateSuggestions, analyzeIntent]);

  // 이벤트 핸들러들
  const handleSubmit = useCallback((e) => {
    e.preventDefault();
    if (!inputValue.trim() || disabled || isTyping) return;

    onSendMessage(inputValue.trim());
    setInputValue('');
    setShowSuggestions(false);
    setShowTemplates(false);
    
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
    }
  }, [inputValue, disabled, isTyping, onSendMessage]);

  const handleKeyDown = useCallback((e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    } else if (e.key === 'Escape') {
      setShowSuggestions(false);
      setShowTemplates(false);
    }
  }, [handleSubmit]);

  const handleSuggestionClick = useCallback((suggestion) => {
    setInputValue(suggestion);
    setShowSuggestions(false);
    textareaRef.current?.focus();
  }, []);

  const handleTemplateClick = useCallback((template) => {
    setInputValue(template.prompt);
    setShowTemplates(false);
    textareaRef.current?.focus();
  }, []);

  const handleTemplateToggle = useCallback(() => {
    setShowTemplates(!showTemplates);
    setShowSuggestions(false);
  }, [showTemplates]);

  // 외부 클릭 시 드롭다운 숨기기
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (suggestionsRef.current && !suggestionsRef.current.contains(event.target)) {
        setShowSuggestions(false);
        setShowTemplates(false);
      }
    };

    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const getPlaceholder = (type) => {
    const placeholders = {
      [AI_REQUEST_TYPES.GENERATE]: "어떤 다이어그램을 만들고 싶으신가요? (예: 사용자 로그인 시퀀스 다이어그램)",
      [AI_REQUEST_TYPES.EXPLAIN]: "다이어그램의 어떤 부분을 설명해드릴까요?",
      [AI_REQUEST_TYPES.IMPROVE]: "다이어그램을 어떻게 개선하고 싶으신가요?",
      [AI_REQUEST_TYPES.FIX]: "어떤 문제를 해결해드릴까요?"
    };
    return placeholders[type] || "AI Assistant에게 자연스럽게 말씀해주세요...";
  };

  const currentTemplates = templates[requestType] || [];

  return (
    <div className={`natural-language-input ${theme} ${disabled ? 'disabled' : ''}`}>
      {/* 요청 타입 선택 */}
      <div className="input-header">
        <div className="request-type-selector">
          <label>요청 타입:</label>
          <select
            value={requestType}
            onChange={(e) => onRequestTypeChange(e.target.value)}
            disabled={disabled || isTyping}
            className="type-select"
          >
            <option value={AI_REQUEST_TYPES.GENERATE}>✨ 다이어그램 생성</option>
            <option value={AI_REQUEST_TYPES.EXPLAIN}>💡 코드 설명</option>
            <option value={AI_REQUEST_TYPES.IMPROVE}>🔧 다이어그램 개선</option>
            <option value={AI_REQUEST_TYPES.FIX}>🩹 오류 수정</option>
          </select>
        </div>
        
        <div className="action-buttons">
          <button
            type="button"
            onClick={handleTemplateToggle}
            className="template-button"
            disabled={disabled || isTyping}
            title="예시 템플릿 보기"
          >
            📝
          </button>
        </div>
      </div>

      {/* 의도 분석 결과 */}
      {analyzedIntent && (
        <div className="intent-analysis">
          <span className="intent-icon">🎯</span>
          <span className="intent-text">
            {analyzedIntent.type} 다이어그램으로 감지됨 (신뢰도: {Math.round(analyzedIntent.confidence * 100)}%)
          </span>
        </div>
      )}

      {/* 메인 입력 영역 */}
      <form onSubmit={handleSubmit} className="input-form">
        <div className="input-container" ref={suggestionsRef}>
          <textarea
            ref={textareaRef}
            value={inputValue}
            onChange={handleInputChange}
            onKeyDown={handleKeyDown}
            placeholder={getPlaceholder(requestType)}
            disabled={disabled || isTyping}
            className="message-input"
            rows={2}
            maxLength={2000}
          />
          
          <button
            type="submit"
            disabled={!inputValue.trim() || disabled || isTyping}
            className="send-button"
            title="메시지 전송 (Enter)"
          >
            {isTyping ? '⏳' : '🚀'}
          </button>

          {/* 실시간 제안 */}
          {showSuggestions && currentSuggestions.length > 0 && (
            <div className="suggestions-dropdown">
              <div className="suggestions-header">💡 제안</div>
              {currentSuggestions.map((suggestion, index) => (
                <div
                  key={index}
                  className="suggestion-item"
                  onClick={() => handleSuggestionClick(suggestion)}
                >
                  {suggestion}
                </div>
              ))}
            </div>
          )}

          {/* 템플릿 드롭다운 */}
          {showTemplates && currentTemplates.length > 0 && (
            <div className="templates-dropdown">
              <div className="templates-header">📝 예시 템플릿</div>
              {currentTemplates.map((template, index) => (
                <div
                  key={index}
                  className="template-item"
                  onClick={() => handleTemplateClick(template)}
                >
                  <div className="template-title">{template.title}</div>
                  <div className="template-description">{template.description}</div>
                </div>
              ))}
            </div>
          )}
        </div>
        
        <div className="input-hints">
          <span className="char-count">{inputValue.length}/2000</span>
          <span className="keyboard-hint">Enter: 전송 | Shift+Enter: 줄바꿈 | Esc: 닫기</span>
        </div>
      </form>
    </div>
  );
};

export default NaturalLanguageInput;
