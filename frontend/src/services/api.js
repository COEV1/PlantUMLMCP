import { apiClient, checkServerConnection } from './apiClient';

// PlantUML API
export const plantUMLAPI = {
  render: (code, format = 'svg') => 
    apiClient.post('/api/plantuml/render', { code, format }),
  
  validate: (code) => 
    apiClient.post('/api/plantuml/validate', { code }),
  
  export: (code, format = 'svg') => 
    apiClient.post('/api/plantuml/export', { code, format }),
  
  getSupportedFormats: () =>
    apiClient.get('/api/plantuml/formats'),
  
  testEngine: () =>
    apiClient.get('/api/plantuml/test'),
  
  getEngineStatus: () =>
    apiClient.get('/api/plantuml/engine/status'),
  
  setEngineMode: (offline = false) =>
    apiClient.post('/api/plantuml/engine/mode', null, { params: { offline } }),
  
  downloadJar: () =>
    apiClient.post('/api/plantuml/engine/download-jar'),
};

// 로컬 파일 시스템 API
export const fileSystemAPI = {
  initializeWorkspace: () =>
    apiClient.post('/api/local-files/workspace/initialize'),
  
  getWorkspaceStatus: () =>
    apiClient.get('/api/local-files/workspace/status'),
  
  createProject: (name, description = '') =>
    apiClient.post('/api/local-files/projects', { name, description }),
  
  listProjects: () =>
    apiClient.get('/api/local-files/projects'),
  
  switchProject: (projectId) =>
    apiClient.post('/api/local-files/projects/switch', { project_id: projectId }),

  listProjectFiles: (projectId, path = '') =>
    apiClient.get(`/api/local-files/projects/${projectId}/files`, { params: { path } }),
  
  readProjectFile: (projectId, filePath) =>
    apiClient.get(`/api/local-files/projects/${projectId}/files/content`, { 
      params: { file_path: filePath } 
    }),
  
  saveProjectFile: (projectId, filePath, content) =>
    apiClient.post(`/api/local-files/projects/${projectId}/files/save`, {
      project_id: projectId,
      file_path: filePath,
      content
    }),
  
  deleteProjectFile: (projectId, filePath) =>
    apiClient.delete(`/api/local-files/projects/${projectId}/files`, {
      params: { file_path: filePath }
    }),
  
  listFiles: (path = '/') => fileSystemAPI.listProjectFiles('default', path),
  readFile: (filePath) => fileSystemAPI.readProjectFile('default', filePath),
  createFile: (fileData) => fileSystemAPI.saveProjectFile('default', fileData.path, fileData.content),
  updateFile: (filePath, content) => fileSystemAPI.saveProjectFile('default', filePath, content),
  deleteItem: (filePath) => fileSystemAPI.deleteProjectFile('default', filePath),
};

// 시스템 API
export const systemAPI = {
  healthCheck: () => apiClient.get('/health'),
  checkConnection: checkServerConnection,
  localFilesHealth: () => apiClient.get('/api/local-files/health'),
};

// 기본 API 객체 (하위 호환성)
const api = {
  ...plantUMLAPI,
  healthCheck: systemAPI.healthCheck,
  checkConnection: systemAPI.checkConnection,
  uploadFile: fileSystemAPI.saveProjectFile,
  downloadFile: fileSystemAPI.readProjectFile,
  listFiles: fileSystemAPI.listFiles,
  deleteFile: fileSystemAPI.deleteItem,
};

export default api;
