import axios from 'axios';

// API 기본 설정
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 요청 인터셉터
apiClient.interceptors.request.use(
  (config) => {
    console.log(`API Request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 응답 인터셉터
apiClient.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('API Error:', error);
    
    if (error.code === 'ECONNABORTED') {
      throw new Error('요청 시간이 초과되었습니다.');
    }
    
    if (!error.response) {
      throw new Error('서버에 연결할 수 없습니다.');
    }
    
    return Promise.reject(error);
  }
);

// API 메서드들
const api = {
  // 헬스체크
  healthCheck: () => apiClient.get('/health'),
  
  // PlantUML 렌더링
  renderPlantUML: (code, format = 'svg') => 
    apiClient.post('/api/plantuml/render', { code, format }),
  
  // PlantUML 문법 검증
  validatePlantUML: (code) => 
    apiClient.post('/api/plantuml/validate', { code }),
  
  // 파일 업로드
  uploadFile: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return apiClient.post('/api/files/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
  },
  
  // 파일 다운로드
  downloadFile: (filename) => 
    apiClient.get(`/api/files/download/${filename}`, { responseType: 'blob' }),
  
  // 파일 목록 조회
  listFiles: () => apiClient.get('/api/files/list'),
  
  // 파일 삭제
  deleteFile: (filename) => apiClient.delete(`/api/files/${filename}`),
};

export default api;
