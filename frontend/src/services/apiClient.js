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
    console.error('API Request Error:', error);
    return Promise.reject(error);
  }
);

// 응답 인터셉터
apiClient.interceptors.response.use(
  (response) => {
    console.log(`API Response: ${response.status} ${response.config.url}`);
    return response;
  },
  (error) => {
    console.error('API Response Error:', error);
    
    // 네트워크 오류 처리
    if (error.code === 'ECONNABORTED') {
      throw new Error('요청 시간이 초과되었습니다.');
    }
    
    if (!error.response) {
      throw new Error('서버에 연결할 수 없습니다. 백엔드 서버가 실행 중인지 확인해주세요.');
    }
    
    // HTTP 상태 코드별 처리
    switch (error.response.status) {
      case 404:
        throw new Error('요청한 리소스를 찾을 수 없습니다.');
      case 500:
        throw new Error('서버 내부 오류가 발생했습니다.');
      default:
        throw error;
    }
  }
);

// 연결 상태 확인 함수
export const checkServerConnection = async () => {
  try {
    const response = await apiClient.get('/api/health');
    return {
      connected: true,
      status: response.data,
      message: '서버 연결 성공'
    };
  } catch (error) {
    return {
      connected: false,
      error: error.message,
      message: '서버 연결 실패'
    };
  }
};
// 기본 API 메서드들
const api = {
  // 헬스체크
  healthCheck: () => apiClient.get('/api/health'),
  
  // PlantUML 렌더링
  renderPlantUML: (code, format = 'svg') => 
    apiClient.post('/api/plantuml/render', { code, format }),
  
  // PlantUML 문법 검증
  validatePlantUML: (code) => 
    apiClient.post('/api/plantuml/validate', { code }),
  
  // 파일 업로드 (기본)
  uploadFile: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return apiClient.post('/api/files/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
  },
  
  // 파일 다운로드 (기본)
  downloadFile: (filename) => 
    apiClient.get(`/api/files/download/${filename}`, { responseType: 'blob' }),
  
  // 파일 목록 조회 (기본)
  listFiles: () => apiClient.get('/api/files/list'),
  
  // 파일 삭제 (기본)
  deleteFile: (filename) => apiClient.delete(`/api/files/${filename}`),
  
  // 서버 연결 상태 확인
  checkConnection: checkServerConnection,
};

export { apiClient };
export default api;