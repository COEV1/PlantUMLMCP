/**
 * PlantUML 관련 유틸리티 함수들
 */

/**
 * PlantUML 코드의 기본 문법 검증
 * @param {string} code - 검증할 PlantUML 코드
 * @returns {Object} - { isValid: boolean, errors: string[] }
 */
export const validatePlantUMLSyntax = (code) => {
  const errors = [];
  
  if (!code || !code.trim()) {
    errors.push('코드가 비어있습니다.');
    return { isValid: false, errors };
  }
  
  const trimmedCode = code.trim();
  
  // @startuml 체크
  if (!trimmedCode.toLowerCase().includes('@startuml')) {
    errors.push('@startuml 태그가 필요합니다.');
  }
  
  // @enduml 체크
  if (!trimmedCode.toLowerCase().includes('@enduml')) {
    errors.push('@enduml 태그가 필요합니다.');
  }
  
  // 괄호 균형 체크
  const openBraces = (trimmedCode.match(/\{/g) || []).length;
  const closeBraces = (trimmedCode.match(/\}/g) || []).length;
  if (openBraces !== closeBraces) {
    errors.push('중괄호의 개수가 맞지 않습니다.');
  }
  
  return {
    isValid: errors.length === 0,
    errors
  };
};

/**
 * PlantUML 코드에서 다이어그램 타입 추출
 * @param {string} code - PlantUML 코드
 * @returns {string} - 다이어그램 타입
 */
export const getPlantUMLDiagramType = (code) => {
  if (!code) return 'unknown';
  
  const lowerCode = code.toLowerCase();
  
  if (lowerCode.includes('participant') || lowerCode.includes('->') || lowerCode.includes('-->')) {
    return 'sequence';
  }
  if (lowerCode.includes('class ') || lowerCode.includes('interface ')) {
    return 'class';
  }
  if (lowerCode.includes('usecase') || lowerCode.includes('actor')) {
    return 'usecase';
  }
  if (lowerCode.includes('state ') || lowerCode.includes('[*]')) {
    return 'state';
  }
  if (lowerCode.includes('activity') || lowerCode.includes('start') || lowerCode.includes('stop')) {
    return 'activity';
  }
  if (lowerCode.includes('component') || lowerCode.includes('package')) {
    return 'component';
  }
  
  return 'unknown';
};

/**
 * 파일 크기를 읽기 쉬운 형태로 포맷
 * @param {number} bytes - 바이트 크기
 * @returns {string} - 포맷된 크기 문자열
 */
export const formatFileSize = (bytes) => {
  if (bytes === 0) return '0 Bytes';
  
  const k = 1024;
  const sizes = ['Bytes', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
};

/**
 * PlantUML 코드에서 기본 템플릿 생성
 * @param {string} type - 다이어그램 타입
 * @returns {string} - 기본 템플릿 코드
 */
export const getPlantUMLTemplate = (type) => {
  const templates = {
    sequence: `@startuml
Alice -> Bob: Authentication Request
Bob --> Alice: Authentication Response
Alice -> Bob: Another authentication Request
Alice <-- Bob: Another authentication Response
@enduml`,
    
    class: `@startuml
class User {
  +String name
  +String email
  +login()
  +logout()
}

class UserManager {
  +createUser()
  +deleteUser()
}

User --> UserManager
@enduml`,
    
    usecase: `@startuml
left to right direction
actor "User" as usr
rectangle Application {
  usr --> (Login)
  usr --> (Browse Content)
  usr --> (Create Account)
}
@enduml`,
    
    activity: `@startuml
start
:User Action;
if (Condition?) then (yes)
  :Process A;
else (no)
  :Process B;
endif
:End Action;
stop
@enduml`,
    
    state: `@startuml
[*] --> State1
State1 --> [*]
State1 : This is a string
State1 : It can be long
State1 --> State2
State2 --> [*]
@enduml`,
    
    component: `@startuml
package "Some Group" {
  HTTP - [First Component]
  [Another Component]
}

node "Other Groups" {
  FTP - [Second Component]
  [First Component] --> FTP
}

cloud {
  [Example 1]
}
@enduml`
  };
  
  return templates[type] || templates.sequence;
};

/**
 * 다운로드할 파일 생성 및 다운로드 실행
 * @param {string} content - 파일 내용
 * @param {string} filename - 파일명
 * @param {string} mimeType - MIME 타입
 */
export const downloadFile = (content, filename, mimeType = 'text/plain') => {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  
  URL.revokeObjectURL(url);
};

/**
 * 로컬 스토리지에서 값 가져오기 (안전한 방법)
 * @param {string} key - 키
 * @param {*} defaultValue - 기본값
 * @returns {*} - 저장된 값 또는 기본값
 */
export const getFromLocalStorage = (key, defaultValue = null) => {
  try {
    const item = localStorage.getItem(key);
    return item ? JSON.parse(item) : defaultValue;
  } catch (error) {
    console.warn('localStorage에서 읽기 실패:', error);
    return defaultValue;
  }
};

/**
 * 로컬 스토리지에 값 저장하기 (안전한 방법)
 * @param {string} key - 키
 * @param {*} value - 저장할 값
 */
export const saveToLocalStorage = (key, value) => {
  try {
    localStorage.setItem(key, JSON.stringify(value));
  } catch (error) {
    console.warn('localStorage에 저장 실패:', error);
  }
};
