import { apiClient } from './apiClient';

export const aiAPI = {
  submitRequest: async (type, prompt, context = '', options = {}) => {
    try {
      const response = await apiClient.post('/api/ai/request', {
        type, prompt, context,
        options: { priority: 'normal', timeout: 30, ...options }
      });
      return response.data;
    } catch (error) {
      console.error('AI 요청 실패:', error);
      throw error;
    }
  },

  getRequestStatus: async (requestId) => {
    try {
      const response = await apiClient.get(`/api/ai/request/${requestId}/status`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  checkConnection: async () => {
    try {
      const response = await apiClient.get('/api/ai/health');
      return response.data;
    } catch (error) {
      return { status: 'error', connected: false, error: error.message };
    }
  },

  pollForResponse: async (requestId, interval = 1000, maxAttempts = 30) => {
    for (let attempt = 0; attempt < maxAttempts; attempt++) {
      try {
        const status = await aiAPI.getRequestStatus(requestId);
        if (status.status === 'completed') return status.result;
        if (status.status === 'failed') throw new Error(status.error);
        await new Promise(resolve => setTimeout(resolve, interval));
      } catch (error) {
        if (attempt === maxAttempts - 1) throw error;
      }
    }
    throw new Error('AI 응답 시간 초과');
  }
};

export const aiHelpers = {
  extractPlantUMLCode: (response) => {
    if (typeof response === 'string') {
      const codeBlockRegex = /```(?:plantuml|puml)?\s*([\s\S]*?)```/gi;
      const match = codeBlockRegex.exec(response);
      if (match) return match[1].trim();
      
      const plantUMLRegex = /@startuml[\s\S]*?@enduml/gi;
      const plantUMLMatch = plantUMLRegex.exec(response);
      if (plantUMLMatch) return plantUMLMatch[0];
      
      return response.trim();
    }
    return response?.plantuml_code || response?.code || response?.content || '';
  }
};

export default aiAPI;
