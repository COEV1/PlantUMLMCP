import React, { useState, useRef, useCallback } from 'react';
import { AI_REQUEST_TYPES } from './types';

const ChatInput = ({
  onSendMessage,
  requestType,
  onRequestTypeChange,
  disabled = false,
  isTyping = false
}) => {
  const [inputValue, setInputValue] = useState('');
  const textareaRef = useRef(null);

  const handleSubmit = useCallback((e) => {
    e.preventDefault();
    if (!inputValue.trim() || disabled || isTyping) return;

    onSendMessage(inputValue.trim());
    setInputValue('');
    
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
    }
  }, [inputValue, disabled, isTyping, onSendMessage]);

  const handleKeyDown = useCallback((e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  }, [handleSubmit]);

  const handleInputChange = useCallback((e) => {
    setInputValue(e.target.value);
    
    const textarea = e.target;
    textarea.style.height = 'auto';
    textarea.style.height = textarea.scrollHeight + 'px';
  }, []);

  const getPlaceholder = (type) => {
    const placeholders = {
      [AI_REQUEST_TYPES.GENERATE]: "생성할 다이어그램을 설명해주세요...",
      [AI_REQUEST_TYPES.EXPLAIN]: "설명이 필요한 부분을 알려주세요...",
      [AI_REQUEST_TYPES.IMPROVE]: "개선하고 싶은 점을 알려주세요...",
      [AI_REQUEST_TYPES.FIX]: "수정이 필요한 문제점을 설명해주세요..."
    };
    return placeholders[type] || "AI Assistant에게 메시지를 보내세요...";
  };

  return (
    <div className={`chat-input ${disabled ? 'disabled' : ''}`}>
      <div className="input-header">
        <div className="request-type-selector">
          <label>요청 타입:</label>
          <select
            value={requestType}
            onChange={(e) => onRequestTypeChange(e.target.value)}
            disabled={disabled || isTyping}
            className="type-select"
          >
            <option value={AI_REQUEST_TYPES.GENERATE}>
              ✨ 다이어그램 생성
            </option>
            <option value={AI_REQUEST_TYPES.EXPLAIN}>
              💡 코드 설명
            </option>
            <option value={AI_REQUEST_TYPES.IMPROVE}>
              🔧 다이어그램 개선
            </option>
            <option value={AI_REQUEST_TYPES.FIX}>
              🩹 오류 수정
            </option>
          </select>
        </div>
      </div>

      <form onSubmit={handleSubmit} className="input-form">
        <div className="input-container">
          <textarea
            ref={textareaRef}
            value={inputValue}
            onChange={handleInputChange}
            onKeyDown={handleKeyDown}
            placeholder={getPlaceholder(requestType)}
            disabled={disabled || isTyping}
            className="message-input"
            rows={1}
            maxLength={1000}
          />
          
          <button
            type="submit"
            disabled={!inputValue.trim() || disabled || isTyping}
            className="send-button"
            title="메시지 전송 (Enter)"
          >
            {isTyping ? '⏳' : '➤'}
          </button>
        </div>
        
        <div className="input-hints">
          <span className="char-count">
            {inputValue.length}/1000
          </span>
          <span className="keyboard-hint">
            Enter: 전송 | Shift+Enter: 줄바꿈
          </span>
        </div>
      </form>
    </div>
  );
};

export default ChatInput;
