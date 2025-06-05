/**
 * AI 채팅 컴포넌트 관련 타입 정의
 */

export const MESSAGE_TYPES = {
  USER: 'user',
  AI: 'ai'
};

export const MESSAGE_STATUS = {
  SENDING: 'sending',
  SENT: 'sent',
  ERROR: 'error',
  PROCESSING: 'processing'
};

export const CONNECTION_STATUS = {
  DISCONNECTED: 'disconnected',
  CONNECTING: 'connecting',
  CONNECTED: 'connected',
  ERROR: 'error'
};

export const AI_REQUEST_TYPES = {
  GENERATE: 'generate',
  EXPLAIN: 'explain',
  IMPROVE: 'improve',
  FIX: 'fix'
};

/**
 * 메시지 생성 헬퍼 함수
 */
export function createMessage(content, sender, metadata = {}) {
  return {
    id: `msg_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`,
    sender,
    content,
    timestamp: new Date(),
    status: MESSAGE_STATUS.SENT,
    metadata
  };
}

/**
 * AI 요청 생성 헬퍼 함수
 */
export function createAIRequest(type, prompt, context = '', options = {}) {
  return {
    type,
    prompt,
    context,
    options
  };
}
