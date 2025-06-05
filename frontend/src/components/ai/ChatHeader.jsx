import React from 'react';
import { CONNECTION_STATUS } from './types';

const ChatHeader = ({
  connectionStatus,
  isOnline,
  isExpanded,
  onToggleExpand,
  onClearChat,
  messagesCount = 0
}) => {
  const getStatusIndicator = () => {
    if (!isOnline) {
      return { text: '오프라인', color: 'gray', icon: '🔌' };
    }
    
    switch (connectionStatus) {
      case CONNECTION_STATUS.CONNECTED:
        return { text: 'AI 연결됨', color: 'green', icon: '🤖' };
      case CONNECTION_STATUS.CONNECTING:
        return { text: '연결 중...', color: 'yellow', icon: '⏳' };
      case CONNECTION_STATUS.ERROR:
        return { text: '연결 오류', color: 'red', icon: '❌' };
      default:
        return { text: 'AI 미연결', color: 'gray', icon: '💤' };
    }
  };

  const status = getStatusIndicator();

  return (
    <div className="chat-header">
      <div className="chat-header-left">
        <button
          className="chat-toggle-btn"
          onClick={onToggleExpand}
          title={isExpanded ? "AI 채팅 접기" : "AI 채팅 펼치기"}
        >
          <span className="chat-icon">💬</span>
          <span className="chat-title">AI Assistant</span>
          <span className={`expand-icon ${isExpanded ? 'expanded' : ''}`}>
            {isExpanded ? '▼' : '▶'}
          </span>
        </button>
      </div>

      <div className="chat-header-center">
        <div className={`status-indicator ${status.color}`}>
          <span className="status-icon">{status.icon}</span>
          <span className="status-text">{status.text}</span>
        </div>
        {messagesCount > 0 && (
          <span className="messages-count">{messagesCount}개 메시지</span>
        )}
      </div>

      <div className="chat-header-right">
        {isExpanded && (
          <button
            className="clear-chat-btn"
            onClick={onClearChat}
            title="채팅 기록 삭제"
            disabled={messagesCount === 0}
          >
            🗑️
          </button>
        )}
      </div>
    </div>
  );
};

export default ChatHeader;
