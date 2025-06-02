import apiClient from './apiClient';

// PlantUML API
export const plantUMLAPI = {
  render: (code, format = 'svg') => 
    apiClient.post('/api/plantuml/render', { code, format }),
  
  validate: (code) => 
    apiClient.post('/api/plantuml/validate', { code }),
  
  getSupportedFormats: () =>
    apiClient.get('/api/plantuml/formats'),
};

// 파일 시스템 API
export const fileSystemAPI = {
  // 파일 목록 조회
  listFiles: (path = '/') => 
    apiClient.get('/api/filesystem/list', { params: { path } }),
  
  // 파일 읽기
  readFile: (filePath) => 
    apiClient.get('/api/filesystem/read', { params: { path: filePath } }),
  
  // 파일 생성/저장
  createFile: (fileData) => 
    apiClient.post('/api/filesystem/create', fileData),
  
  // 파일 업데이트
  updateFile: (filePath, content) => 
    apiClient.put('/api/filesystem/update', { path: filePath, content }),
  
  // 파일 삭제
  deleteItem: (filePath) => 
    apiClient.delete('/api/filesystem/delete', { params: { path: filePath } }),
  
  // 폴더 생성
  createFolder: (folderData) => 
    apiClient.post('/api/filesystem/folder', folderData),
  
  // 파일 업로드
  uploadFile: (fileData) => {
    if (fileData instanceof FormData) {
      return apiClient.post('/api/filesystem/upload', fileData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
    } else {
      return apiClient.post('/api/filesystem/upload', fileData);
    }
  },
  
  // 파일 다운로드
  downloadFile: (filePath, format = 'puml') => 
    apiClient.get('/api/filesystem/download', { 
      params: { path: filePath, format },
      responseType: 'blob' 
    }),
  
  // 파일 이름 변경
  renameItem: (oldPath, newPath) => 
    apiClient.put('/api/filesystem/rename', { oldPath, newPath }),
  
  // 파일 복사
  copyItem: (sourcePath, targetPath) => 
    apiClient.post('/api/filesystem/copy', { sourcePath, targetPath }),
  
  // 파일 이동
  moveItem: (sourcePath, targetPath) => 
    apiClient.put('/api/filesystem/move', { sourcePath, targetPath }),
  
  // 파일 검색
  searchFiles: (query, path = '/') => 
    apiClient.get('/api/filesystem/search', { params: { query, path } }),
  
  // 최근 파일 목록
  getRecentFiles: (limit = 10) => 
    apiClient.get('/api/filesystem/recent', { params: { limit } }),
  
  // 파일 정보 조회
  getFileInfo: (filePath) => 
    apiClient.get('/api/filesystem/info', { params: { path: filePath } }),
};

// 사용자 설정 API
export const settingsAPI = {
  // 설정 조회
  getSettings: () => 
    apiClient.get('/api/settings'),
  
  // 설정 저장
  saveSettings: (settings) => 
    apiClient.post('/api/settings', settings),
  
  // 테마 설정
  setTheme: (theme) => 
    apiClient.put('/api/settings/theme', { theme }),
  
  // 편집기 설정
  setEditorConfig: (config) => 
    apiClient.put('/api/settings/editor', config),
};

// AI 연동 API (MCP)
export const aiAPI = {
  // AI 연결 상태 확인
  checkConnection: () => 
    apiClient.get('/api/ai/status'),
  
  // AI에게 다이어그램 생성 요청
  generateDiagram: (prompt, diagramType = 'sequence') => 
    apiClient.post('/api/ai/generate', { prompt, diagramType }),
  
  // AI에게 다이어그램 개선 요청
  improveDiagram: (code, instructions) => 
    apiClient.post('/api/ai/improve', { code, instructions }),
  
  // AI에게 다이어그램 설명 요청
  explainDiagram: (code) => 
    apiClient.post('/api/ai/explain', { code }),
  
  // AI에게 오류 수정 요청
  fixErrors: (code, errors) => 
    apiClient.post('/api/ai/fix', { code, errors }),
  
  // 사용 가능한 AI 모델 목록
  getAvailableModels: () => 
    apiClient.get('/api/ai/models'),
  
  // AI 모델 설정
  setModel: (modelId) => 
    apiClient.put('/api/ai/model', { modelId }),
};

// 템플릿 API
export const templateAPI = {
  // 템플릿 목록 조회
  getTemplates: (category = 'all') => 
    apiClient.get('/api/templates', { params: { category } }),
  
  // 템플릿 상세 조회
  getTemplate: (templateId) => 
    apiClient.get(`/api/templates/${templateId}`),
  
  // 사용자 정의 템플릿 저장
  saveTemplate: (templateData) => 
    apiClient.post('/api/templates', templateData),
  
  // 템플릿 삭제
  deleteTemplate: (templateId) => 
    apiClient.delete(`/api/templates/${templateId}`),
  
  // 템플릿 카테고리 목록
  getCategories: () => 
    apiClient.get('/api/templates/categories'),
};

// 공유 API
export const shareAPI = {
  // 다이어그램 공유 링크 생성
  createShareLink: (fileData, options = {}) => 
    apiClient.post('/api/share/create', { fileData, options }),
  
  // 공유 다이어그램 조회
  getSharedDiagram: (shareId) => 
    apiClient.get(`/api/share/${shareId}`),
  
  // 공유 링크 목록 조회
  getSharedLinks: () => 
    apiClient.get('/api/share/list'),
  
  // 공유 링크 삭제
  deleteShareLink: (shareId) => 
    apiClient.delete(`/api/share/${shareId}`),
  
  // 공유 링크 설정 업데이트
  updateShareSettings: (shareId, settings) => 
    apiClient.put(`/api/share/${shareId}/settings`, settings),
};

// 내보내기 API
export const exportAPI = {
  // 다이어그램 내보내기
  exportDiagram: (code, format, options = {}) => 
    apiClient.post('/api/export', { code, format, options }, {
      responseType: 'blob'
    }),
  
  // 지원되는 내보내기 형식 목록
  getSupportedFormats: () => 
    apiClient.get('/api/export/formats'),
  
  // 배치 내보내기
  batchExport: (files, format, options = {}) => 
    apiClient.post('/api/export/batch', { files, format, options }, {
      responseType: 'blob'
    }),
};

// 헬스체크 및 시스템 API
export const systemAPI = {
  // 헬스체크
  healthCheck: () => 
    apiClient.get('/health'),
  
  // 시스템 정보
  getSystemInfo: () => 
    apiClient.get('/api/system/info'),
  
  // 서버 상태
  getServerStatus: () => 
    apiClient.get('/api/system/status'),
  
  // 로그 조회
  getLogs: (level = 'info', limit = 100) => 
    apiClient.get('/api/system/logs', { params: { level, limit } }),
};

// 기본 API 객체 (하위 호환성)
const api = {
  ...plantUMLAPI,
  healthCheck: systemAPI.healthCheck,
  uploadFile: fileSystemAPI.uploadFile,
  downloadFile: fileSystemAPI.downloadFile,
  listFiles: fileSystemAPI.listFiles,
  deleteFile: fileSystemAPI.deleteItem,
};

export default api;
