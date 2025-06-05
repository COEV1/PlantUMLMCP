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
