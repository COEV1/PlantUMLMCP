# 파일 저장/불러오기 기능 구현 연구노트

**날짜**: 2025-06-05  
**작업**: task-164 "파일 저장/불러오기"  
**상태**: 완료 (승인 대기)  

## 📋 작업 개요

로컬 파일 CRUD 작업과 파일 선택 및 편집 기능을 완전히 구현하여 사용자가 PlantUML 파일을 자유롭게 관리할 수 있는 환경을 제공했습니다.

## 🎯 구현 내용

### 1. 커스텀 파일 관리 훅 (`useFileManager.js`)

#### 핵심 기능
```javascript
export const useFileManager = (options = {}) => {
  const [currentFile, setCurrentFile] = useState(null);
  const [files, setFiles] = useState([]);
  const [isDirty, setIsDirty] = useState(false);
  
  // 파일 CRUD 작업
  const loadFiles = useCallback(async () => { /* ... */ });
  const loadFile = useCallback(async (filePath) => { /* ... */ });
  const saveFile = useCallback(async (filePath, content) => { /* ... */ });
  
  return { currentFile, files, isDirty, loadFiles, loadFile, saveFile };
};
```

#### 상태 관리
- **currentFile**: 현재 편집 중인 파일 정보
- **files**: 전체 파일 목록
- **isDirty**: 저장되지 않은 변경사항 존재 여부
- **loading/error**: 비동기 작업 상태

### 2. FileExplorer 컴포넌트 개선

#### 새로운 기능
- **새 파일 생성**: 다이얼로그를 통한 직관적 파일 생성
- **파일 업로드**: .puml 파일 드래그 앤 드롭 지원
- **파일 목록 관리**: 실시간 목록 업데이트
- **컨텍스트 메뉴**: 우클릭으로 파일 작업 접근

#### UI 개선사항
```jsx
{showNewFileDialog && (
  <div className="dialog-overlay">
    <div className="dialog">
      <h4>새 파일 만들기</h4>
      <input
        type="text"
        value={newFileName}
        onChange={(e) => setNewFileName(e.target.value)}
        placeholder="파일명을 입력하세요"
        autoFocus
      />
      <div className="dialog-actions">
        <button onClick={() => setShowNewFileDialog(false)}>취소</button>
        <button onClick={handleCreateNewFile}>생성</button>
      </div>
    </div>
  </div>
)}
```

### 3. App 컴포넌트 통합

#### 파일 상태 동기화
```javascript
const {
  currentFile, files, isDirty, loadFile, saveFile, updateContent
} = useFileManager({
  onFileChange: (file) => {
    if (file && file.content) {
      setPlantUMLCode(file.content);
    }
  }
});

const handleCodeChange = useCallback((newCode) => {
  setPlantUMLCode(newCode);
  updateContent(newCode); // 파일 상태 업데이트
}, [updateContent]);
```

#### 키보드 단축키
```javascript
useEffect(() => {
  const handleKeyDown = (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 's') {
      e.preventDefault();
      handleSave(); // Ctrl+S로 빠른 저장
    }
  };
  
  window.addEventListener('keydown', handleKeyDown);
  return () => window.removeEventListener('keydown', handleKeyDown);
}, [handleSave]);
```

### 4. 파일 다운로드 기능

#### useFileDownload 훅
```javascript
export const useFileDownload = () => {
  const downloadFile = useCallback((content, filename, mimeType = 'text/plain') => {
    const blob = new Blob([content], { type: mimeType });
    const url = URL.createObjectURL(blob);
    
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    
    URL.revokeObjectURL(url);
  }, []);
  
  return { downloadFile };
};
```

## 🔧 기술적 도전과 해결

### 도전 1: 파일 상태와 에디터 동기화
**문제**: 파일 선택 시 에디터 내용과 파일 상태가 일치하지 않음  
**해결**: `updateContent` 함수로 양방향 데이터 바인딩 구현

### 도전 2: 오프라인 모드 지원
**문제**: 백엔드 연결 실패 시 파일 관리 불가  
**해결**: 로컬 스토리지 폴백 및 기본 예제 파일 제공

### 도전 3: 파일명 검증 및 확장자 처리
**문제**: 사용자가 입력한 파일명의 일관성 보장  
**해결**: `.puml` 확장자 자동 추가 및 파일명 검증 로직

## 📊 구현 결과

### 지원 파일 작업
- ✅ 새 파일 생성
- ✅ 기존 파일 불러오기
- ✅ 파일 저장 (덮어쓰기)
- ✅ 파일 다운로드
- ✅ 파일 업로드
- ✅ 파일 목록 관리

### 사용자 경험
- **실시간 상태 표시**: isDirty 플래그로 저장 필요 여부 표시
- **키보드 단축키**: Ctrl+S로 빠른 저장
- **드래그 앤 드롭**: 파일 업로드 편의성
- **자동 확장자**: .puml 확장자 자동 추가

### 성능 최적화
- **비동기 처리**: 모든 파일 작업 비동기 수행
- **에러 처리**: 각 작업별 적절한 에러 핸들링
- **메모리 관리**: Blob URL 적절한 해제

## 🧪 테스트 도구

### fileOperationsTest.js
```javascript
const testCases = [
  {
    name: '새 파일 생성',
    fileName: 'test_sequence.puml',
    content: `@startuml\nparticipant User\n@enduml`
  },
  // 다양한 테스트 케이스...
];
```

### 성능 측정
- 파일 저장 시간 측정
- 대량 파일 처리 테스트
- 특수 문자 파일명 지원 확인

## 🚀 다음 단계

1. **오류 처리 강화** (task-165)
2. **다이어그램 내보내기** (task-166)
3. **테마 시스템** (task-167)

## 📝 배운 점

1. **상태 동기화**: React에서 복잡한 상태 관리의 중요성
2. **사용자 경험**: 즉각적인 피드백이 사용성에 미치는 영향
3. **에러 처리**: 네트워크 오류 시 graceful degradation 구현

## 💡 개선 아이디어

1. **자동 저장**: 일정 시간마다 자동 저장 기능
2. **버전 관리**: 파일 변경 이력 추적
3. **파일 검색**: 대용량 프로젝트에서 파일 빠른 검색
4. **폴더 구조**: 계층적 파일 관리 시스템

---

**결론**: 완전한 파일 관리 시스템이 구현되어 사용자가 PlantUML 파일을 자유롭게 생성, 편집, 저장할 수 있는 환경이 완성되었습니다.
