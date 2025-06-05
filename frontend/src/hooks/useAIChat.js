import { useState, useCallback, useRef, useEffect } from 'react';
import { aiAPI, aiHelpers } from '../services/aiApi';
import { 
  MESSAGE_TYPES, 
  MESSAGE_STATUS, 
  CONNECTION_STATUS,
  createMessage 
} from '../components/ai/types';

/**
 * AI 채팅 상태 관리 훅 - 실제 AI API 연동
 */
export function useAIChat(options = {}) {
  const {
    maxMessages = 100,
    onConnectionChange,
    onMessageReceived,
    onError
  } = options;

  const [messages, setMessages] = useState([]);
  const [connectionStatus, setConnectionStatus] = useState(CONNECTION_STATUS.DISCONNECTED);
  const [isTyping, setIsTyping] = useState(false);
  const [currentRequest, setCurrentRequest] = useState(null);
  const messagesEndRef = useRef(null);

  const checkAIConnection = useCallback(async () => {
    try {
      const response = await aiAPI.checkConnection();
      const newStatus = response.connected 
        ? CONNECTION_STATUS.CONNECTED 
        : CONNECTION_STATUS.DISCONNECTED;
      
      setConnectionStatus(newStatus);
      onConnectionChange?.(newStatus);
      return response.connected;
    } catch (error) {
      setConnectionStatus(CONNECTION_STATUS.ERROR);
      onConnectionChange?.(CONNECTION_STATUS.ERROR);
      return false;
    }
  }, [onConnectionChange]);

  useEffect(() => {
    checkAIConnection();
    const interval = setInterval(checkAIConnection, 30000);
    return () => clearInterval(interval);
  }, [checkAIConnection]);

  /**
   * 메시지 추가
   */
  const addMessage = useCallback((message) => {
    setMessages(prev => {
      const newMessages = [...prev, message];
      if (newMessages.length > maxMessages) {
        return newMessages.slice(-maxMessages);
      }
      return newMessages;
    });
    onMessageReceived?.(message);
  }, [maxMessages, onMessageReceived]);

  /**
   * 사용자 메시지 전송 및 AI 응답 처리
   */
  const sendMessage = useCallback(async (content, requestType = 'generate', context = '') => {
    if (!content.trim() || connectionStatus !== CONNECTION_STATUS.CONNECTED) {
      return false;
    }

    // 사용자 메시지 추가
    const userMessage = createMessage(content, MESSAGE_TYPES.USER);
    addMessage(userMessage);

    // AI 처리 시작
    setIsTyping(true);
    const processingMessage = createMessage(
      'AI가 응답을 준비하고 있습니다...', 
      MESSAGE_TYPES.AI,
      { status: MESSAGE_STATUS.PROCESSING }
    );
    const processingMessageId = processingMessage.id;
    addMessage(processingMessage);

    try {
      // AI 요청 제출
      const request = await aiAPI.submitRequest(requestType, content, context);
      setCurrentRequest(request);

      // 응답 폴링 및 처리
      const result = await aiAPI.pollForResponse(request.request_id);
      
      // PlantUML 코드 추출
      const plantUMLCode = aiHelpers.extractPlantUMLCode(result.content || result);
      
      // AI 응답 메시지로 교체
      const aiMessage = createMessage(
        result.content || result.response || '응답을 받았습니다.',
        MESSAGE_TYPES.AI,
        { 
          plantUMLCode: plantUMLCode || null,
          requestType,
          requestId: request.request_id
        }
      );

      // 처리 중 메시지를 AI 응답으로 교체
      setMessages(prev => prev.map(msg => 
        msg.id === processingMessageId ? aiMessage : msg
      ));

      setIsTyping(false);
      setCurrentRequest(null);
      return true;

    } catch (error) {
      console.error('AI 요청 처리 오류:', error);
      
      // 오류 메시지로 교체
      const errorMessage = createMessage(
        `오류가 발생했습니다: ${error.message}`,
        MESSAGE_TYPES.AI,
        { status: MESSAGE_STATUS.ERROR }
      );

      setMessages(prev => prev.map(msg => 
        msg.id === processingMessageId ? errorMessage : msg
      ));

      setIsTyping(false);
      setCurrentRequest(null);
      onError?.(error);
      return false;
    }
  }, [connectionStatus, addMessage, onError]);

  /**
   * 채팅 초기화
   */
  const clearChat = useCallback(() => {
    setMessages([]);
    setCurrentRequest(null);
    setIsTyping(false);
  }, []);

  /**
   * 메시지 상태 업데이트
   */
  const updateMessageStatus = useCallback((messageId, status, content) => {
    setMessages(prev => prev.map(msg => 
      msg.id === messageId 
        ? { ...msg, status, ...(content && { content }) }
        : msg
    ));
  }, []);

  return {
    messages,
    connectionStatus,
    isTyping,
    currentRequest,
    sendMessage,
    addMessage,
    updateMessageStatus,
    clearChat,
    checkAIConnection,
    messagesEndRef
  };
}
