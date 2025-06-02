import { apiClient, checkServerConnection } from './apiClient';

// PlantUML API - Backend 엔드포인트에 맞게 수정
export const plantUMLAPI = {
  // PlantUML 코드 렌더링
  render: (code, format = 'svg') => 
    apiClient.post('/api/plantuml/render', { code, format }),
  
  // PlantUML 코드 검증
  validate: (code) => 
    apiClient.post('/api/plantuml/validate', { code }),
  
  // 지원되는 형식 목록
  getSupportedFormats: () =>
    apiClient.get('/api/plantuml/formats'),
  
  // PlantUML 엔진 테스트
  testEngine: () =>
    apiClient.get('/api/plantuml/test'),
  
  // 엔진 상태 확인
  getEngineStatus: () =>
    apiClient.get('/api/plantuml/engine/status'),
  
  // 엔진 모드 설정 (온라인/오프라인)
  setEngineMode: (offline = false) =>
    apiClient.post('/api/plantuml/engine/mode', null, { params: { offline } }),
  
  // PlantUML JAR 다운로드 (오프라인 모드용)
  downloadJar: () =>
    apiClient.post('/api/plantuml/engine/download-jar'),
};

// 로컬 파일 시스템 API - Backend 실제 엔드포인트 사용
export const fileSystemAPI = {
  // 워크스페이스 초기화
  initializeWorkspace: () =>
    apiClient.post('/api/local-files/workspace/initialize'),
  
  // 워크스페이스 상태 조회
  getWorkspaceStatus: () =>
    apiClient.get('/api/local-files/workspace/status'),
  
  // 프로젝트 생성
  createProject: (name, description = '') =>
    apiClient.post('/api/local-files/projects', { name, description }),
  
  // 프로젝트 목록 조회
  listProjects: () =>
    apiClient.get('/api/local-files/projects'),
  
  // 프로젝트 변경
  switchProject: (projectId) =>
    apiClient.post('/api/local-files/projects/switch', { project_id: projectId }),
  
  // 프로젝트 파일 목록
  listProjectFiles: (projectId, path = '') =>
    apiClient.get(`/api/local-files/projects/${projectId}/files`, { params: { path } }),
  
  // 프로젝트 파일 읽기
  readProjectFile: (projectId, filePath) =>
    apiClient.get(`/api/local-files/projects/${projectId}/files/content`, { 
      params: { file_path: filePath } 
    }),
  
  // 프로젝트 파일 저장
  saveProjectFile: (projectId, filePath, content) =>
    apiClient.post(`/api/local-files/projects/${projectId}/files/save`, {
      project_id: projectId,
      file_path: filePath,
      content
    }),
  
  // 프로젝트 파일 삭제
  deleteProjectFile: (projectId, filePath) =>
    apiClient.delete(`/api/local-files/projects/${projectId}/files`, {
      params: { file_path: filePath }
    }),
  
  // 파일 백업 생성
  createFileBackup: (projectId, filePath) =>
    apiClient.post(`/api/local-files/projects/${projectId}/files/backup`, {
      project_id: projectId,
      file_path: filePath
    }),
  
  // 프로젝트 통계
  getProjectStatistics: (projectId) =>
    apiClient.get(`/api/local-files/projects/${projectId}/statistics`),
  
  // 하위 호환성을 위한 기본 메서드들
  listFiles: (path = '/') => fileSystemAPI.listProjectFiles('default', path),
  readFile: (filePath) => fileSystemAPI.readProjectFile('default', filePath),
  createFile: (fileData) => fileSystemAPI.saveProjectFile('default', fileData.path, fileData.content),
  updateFile: (filePath, content) => fileSystemAPI.saveProjectFile('default', filePath, content),
  deleteItem: (filePath) => fileSystemAPI.deleteProjectFile('default', filePath),
};  
  // 프로젝트 파일 읽기
  readProjectFile: (projectId, filePath) =>
    apiClient.get(`/api/local-files/projects/${projectId}/files/content`, { 
      params: { file_path: filePath } 
    }),
  
  // 프로젝트 파일 저장
  saveProjectFile: (projectId, filePath, content) =>
    apiClient.post(`/api/local-files/projects/${projectId}/files/save`, {
      project_id: projectId,
      file_path: filePath,
      content
    }),
  
  // 프로젝트 파일 삭제
  deleteProjectFile: (projectId, filePath) =>
    apiClient.delete(`/api/local-files/projects/${projectId}/files`, {
      params: { file_path: filePath }
    }),
  
  // 파일 백업 생성
  createFileBackup: (projectId, filePath) =>
    apiClient.post(`/api/local-files/projects/${projectId}/files/backup`, {
      project_id: projectId,
      file_path: filePath
    }),
  
  // 프로젝트 통계
  getProjectStatistics: (projectId) =>
    apiClient.get(`/api/local-files/projects/${projectId}/statistics`),
  
  // 하위 호환성을 위한 기본 메서드들
  listFiles: (path = '/') => fileSystemAPI.listProjectFiles('default', path),
  readFile: (filePath) => fileSystemAPI.readProjectFile('default', filePath),
  createFile: (fileData) => fileSystemAPI.saveProjectFile('default', fileData.path, fileData.content),
  updateFile: (filePath, content) => fileSystemAPI.saveProjectFile('default', filePath, content),
  deleteItem: (filePath) => fileSystemAPI.deleteProjectFile('default', filePath),
};

// 시스템 API
export const systemAPI = {
  // 헬스체크
  healthCheck: () => 
    apiClient.get('/health'),
  
  // 서버 연결 상태 확인
  checkConnection: checkServerConnection,
  
  // 로컬 파일 API 헬스체크
  localFilesHealth: () =>
    apiClient.get('/api/local-files/health'),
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
  // 프로젝트 파일 읽기
  readProjectFile: (projectId, filePath) =>
    apiClient.get(`/api/local-files/projects/${projectId}/files/content`, { 
      params: { file_path: filePath } 
    }),
  
  // 프로젝트 파일 저장
  saveProjectFile: (projectId, filePath, content) =>
    apiClient.post(`/api/local-files/projects/${projectId}/files/save`, {
      project_id: projectId,
      file_path: filePath,
      content
    }),
  
  // 프로젝트 파일 삭제
  deleteProjectFile: (projectId, filePath) =>
    apiClient.delete(`/api/local-files/projects/${projectId}/files`, {
      params: { file_path: filePath }
    }),
  
  // 프로젝트 통계
  getProjectStatistics: (projectId) =>
    apiClient.get(`/api/local-files/projects/${projectId}/statistics`),
  
  // 하위 호환성을 위한 메서드들
  listFiles: (path = '/') => fileSystemAPI.listProjectFiles('default', path),
  readFile: (filePath) => fileSystemAPI.readProjectFile('default', filePath),
  createFile: (fileData) => fileSystemAPI.saveProjectFile('default', fileData.path, fileData.content),
  updateFile: (filePath, content) => fileSystemAPI.saveProjectFile('default', filePath, content),
  deleteItem: (filePath) => fileSystemAPI.deleteProjectFile('default', filePath),
};

// 시스템 API
export const systemAPI = {
  // 헬스체크
  healthCheck: () => apiClient.get('/api/health'),
  
  // 서버 연결 상태 확인
  checkConnection: checkServerConnection,
  
  // 로컬 파일 시스템 헬스체크
  localFilesHealthCheck: () => apiClient.get('/api/local-files/health'),
};

// 기본 API 객체 (하위 호환성)
const api = {
  ...plantUMLAPI,
  ...systemAPI,
  // 기본 파일 시스템 메서드들
  uploadFile: fileSystemAPI.uploadFile,
  downloadFile: fileSystemAPI.downloadFile,
  listFiles: fileSystemAPI.listFiles,
  deleteFile: fileSystemAPI.deleteItem,
};

export default api;