import React, { useState, useCallback } from 'react';
import { useAIChat } from '../../hooks/useAIChat';
import { CONNECTION_STATUS, AI_REQUEST_TYPES } from './types';
import ChatMessages from './ChatMessages';
import NaturalLanguageInput from './NaturalLanguageInput';  // 새로운 입력 컴포넌트
import ChatHeader from './ChatHeader';
import './AIChat.css';
import './NaturalLanguageInput.css';  // 새로운 스타일 추가

const AIChat = ({ 
  currentPlantUMLCode = '', onPlantUMLUpdate, theme = 'light', 
  isOnline = true, className = ''
}) => {
  const [isExpanded, setIsExpanded] = useState(false);
  const [selectedRequestType, setSelectedRequestType] = useState(AI_REQUEST_TYPES.GENERATE);

  const {
    messages, connectionStatus, isTyping, sendMessage, clearChat, checkAIConnection
  } = useAIChat({
    maxMessages: 50,
    onConnectionChange: (status) => console.log('AI 연결 상태 변경:', status),
    onMessageReceived: (message) => {
      if (message.metadata?.plantUMLCode && onPlantUMLUpdate) {
        onPlantUMLUpdate(message.metadata.plantUMLCode);
      }
    },
    onError: (error) => console.error('AI 채팅 오류:', error)
  });

  const handleSendMessage = useCallback(async (content) => {
    if (!content.trim()) return;
    
    const context = selectedRequestType === AI_REQUEST_TYPES.IMPROVE ||
                   selectedRequestType === AI_REQUEST_TYPES.FIX ||
                   selectedRequestType === AI_REQUEST_TYPES.EXPLAIN
                   ? currentPlantUMLCode : '';
    
    const success = await sendMessage(content, selectedRequestType, context);
    if (!success) console.error('메시지 전송 실패');
  }, [sendMessage, selectedRequestType, currentPlantUMLCode]);

  const handleClearChat = useCallback(() => {
    if (window.confirm('채팅 기록을 모두 삭제하시겠습니까?')) {
      clearChat();
    }
  }, [clearChat]);

  const handleRetryConnection = useCallback(() => {
    checkAIConnection();
  }, [checkAIConnection]);

  return (
    <div className={`ai-chat ${theme} ${className} ${isExpanded ? 'expanded' : 'collapsed'}`}>
      <ChatHeader
        connectionStatus={connectionStatus}
        isOnline={isOnline}
        isExpanded={isExpanded}
        onToggleExpand={() => setIsExpanded(!isExpanded)}
        onClearChat={handleClearChat}
        messagesCount={messages.length}
      />
      
      {isExpanded && (
        <div className="ai-chat-content">
          {connectionStatus === CONNECTION_STATUS.ERROR && (
            <div className="connection-error-banner">
              <span>AI 서비스에 연결할 수 없습니다.</span>
              <button className="retry-connection-btn" onClick={handleRetryConnection}>
                재연결 시도
              </button>
            </div>
          )}
          
          <ChatMessages messages={messages} isTyping={isTyping} theme={theme} />
          
          <NaturalLanguageInput
            onSendMessage={handleSendMessage}
            requestType={selectedRequestType}
            onRequestTypeChange={setSelectedRequestType}
            disabled={connectionStatus !== CONNECTION_STATUS.CONNECTED}
            isTyping={isTyping}
            theme={theme}
            currentCode={currentPlantUMLCode}
          />
        </div>
      )}
    </div>
  );
};

export default AIChat;
