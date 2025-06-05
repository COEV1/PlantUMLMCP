import React, { useEffect, useRef } from 'react';
import { MESSAGE_TYPES, MESSAGE_STATUS } from './types';

const ChatMessages = ({ messages, isTyping, theme }) => {
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  const copyToClipboard = async (text) => {
    try {
      await navigator.clipboard.writeText(text);
    } catch (err) {
      console.error('클립보드 복사 실패:', err);
    }
  };

  const renderMessage = (message) => {
    const isUser = message.sender === MESSAGE_TYPES.USER;
    const isProcessing = message.status === MESSAGE_STATUS.PROCESSING;

    return (
      <div key={message.id} className={`message ${isUser ? 'user' : 'ai'}`}>
        <div className="message-content">
          <div className="message-text">
            {isProcessing ? (
              <div className="typing-indicator">
                <span>●</span><span>●</span><span>●</span>
              </div>
            ) : (
              message.content
            )}
          </div>
          
          {message.metadata?.plantUMLCode && (
            <div className="plantuml-code-preview">
              <span>📋 PlantUML 코드</span>
              <button
                className="copy-code-btn"
                onClick={() => copyToClipboard(message.metadata.plantUMLCode)}
              >
                📄
              </button>
              <pre>{message.metadata.plantUMLCode}</pre>
            </div>
          )}
        </div>
        
        <div className="message-meta">
          <span>{new Date(message.timestamp).toLocaleTimeString('ko-KR', { 
            hour: '2-digit', minute: '2-digit' })}</span>
        </div>
      </div>
    );
  };

  return (
    <div className={`chat-messages ${theme}`}>
      <div className="messages-container">
        {messages.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon">🤖</div>
            <p><strong>AI Assistant와 대화를 시작해보세요!</strong></p>
            <div className="empty-hint">
              <p>💡 <strong>예시:</strong></p>
              <p>• "사용자 등록 시퀀스 다이어그램 만들어줘"</p>
              <p>• "이 다이어그램을 클래스 다이어그램으로 변환해줘"</p>
              <p>• "현재 코드의 문제점을 찾아서 수정해줘"</p>
              <p>• "다이어그램에 대한 설명을 작성해줘"</p>
            </div>
          </div>
        ) : (
          messages.map(renderMessage)
        )}
        
        {isTyping && (
          <div className="message ai typing">
            <div className="message-content">
              <div className="typing-indicator">
                <span>●</span><span>●</span><span>●</span>
              </div>
            </div>
          </div>
        )}
        
        <div ref={messagesEndRef} />
      </div>
    </div>
  );
};

export default ChatMessages;
