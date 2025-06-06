import { CONNECTION_STATUS } from '../components/ai/types';

class MCPWebSocketService {
  constructor() {
    this.ws = null;
    this.connectionStatus = CONNECTION_STATUS.DISCONNECTED;
    this.reconnectAttempts = 0;
    this.maxReconnectAttempts = 5;
    this.reconnectDelay = 1000;
    this.requestId = 1;
    this.pendingRequests = new Map();
    this.onConnectionChange = null;
    this.onMessage = null;
    this.onError = null;
  }

  setEventHandlers({ onConnectionChange, onMessage, onError }) {
    this.onConnectionChange = onConnectionChange;
    this.onMessage = onMessage;
    this.onError = onError;
  }

  async connect(url = 'ws://localhost:8000/ws/mcp') {
    if (this.connectionStatus === CONNECTION_STATUS.CONNECTING || 
        this.connectionStatus === CONNECTION_STATUS.CONNECTED) {
      return;
    }

    this.updateConnectionStatus(CONNECTION_STATUS.CONNECTING);

    try {
      this.ws = new WebSocket(url);
      
      this.ws.onopen = this.handleOpen.bind(this);
      this.ws.onmessage = this.handleMessage.bind(this);
      this.ws.onclose = this.handleClose.bind(this);
      this.ws.onerror = this.handleError.bind(this);

    } catch (error) {
      console.error('WebSocket 연결 오류:', error);
      this.updateConnectionStatus(CONNECTION_STATUS.ERROR);
      this.onError?.(error);
    }
  }

  disconnect() {
    if (this.ws) {
      this.ws.close();
      this.ws = null;
    }
    this.updateConnectionStatus(CONNECTION_STATUS.DISCONNECTED);
  }

  handleOpen() {
    console.log('MCP WebSocket 연결됨');
    this.updateConnectionStatus(CONNECTION_STATUS.CONNECTED);
    this.reconnectAttempts = 0;
  }

  handleMessage(event) {
    try {
      const message = JSON.parse(event.data);
      this.onMessage?.(message);
    } catch (error) {
      console.error('메시지 파싱 오류:', error);
    }
  }

  handleClose() {
    console.log('MCP WebSocket 연결 종료');
    this.updateConnectionStatus(CONNECTION_STATUS.DISCONNECTED);
    // 자동 재연결 로직
    if (this.reconnectAttempts < this.maxReconnectAttempts) {
      setTimeout(() => {
        this.reconnectAttempts++;
        this.connect();
      }, this.reconnectDelay * this.reconnectAttempts);
    }
  }

  handleError(error) {
    console.error('MCP WebSocket 오류:', error);
    this.updateConnectionStatus(CONNECTION_STATUS.ERROR);
    this.onError?.(error);
  }

  updateConnectionStatus(status) {
    this.connectionStatus = status;
    this.onConnectionChange?.(status);
  }

  sendMessage(message) {
    if (this.connectionStatus === CONNECTION_STATUS.CONNECTED && this.ws) {
      this.ws.send(JSON.stringify(message));
    } else {
      throw new Error('WebSocket이 연결되지 않음');
    }
  }
}

export default new MCPWebSocketService();
