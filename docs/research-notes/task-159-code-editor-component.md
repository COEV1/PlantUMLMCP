# PlantUMLMCP 코드 편집기 컴포넌트 구현 연구노트

## 작업 개요
- **작업 ID**: task-159
- **작업명**: 코드 편집기 컴포넌트
- **완료일**: 2025년 6월 2일
- **담당자**: Claude Sonnet 4

## 구현 내용

### 1. Monaco Editor 완전 통합

#### 1.1 고급 PlantUML 언어 지원
```javascript
// 포괄적인 키워드 지원
const plantUMLKeywords = [
  // 기본 키워드
  '@startuml', '@enduml', '@startmindmap', '@endmindmap',
  
  // 시퀀스 다이어그램
  'participant', 'actor', 'boundary', 'control', 'entity',
  'activate', 'deactivate', 'autonumber',
  
  // 클래스 다이어그램
  'class', 'interface', 'abstract', 'enum', 'package',
  
  // 유스케이스/액티비티 다이어그램
  'usecase', 'start', 'stop', 'if', 'while', 'fork'
];
```

#### 1.2 고급 문법 하이라이팅
- **토큰 분류**: 키워드, 연산자, 문자열, 주석, 숫자, 색상
- **구문 구조**: 중첩된 구조 지원 (클래스, 패키지 등)
- **다중 컨텍스트**: 문자열 내부, 주석 블록 등

#### 1.3 지능형 자동완성
```javascript
// 상황별 자동완성 제안
{
  label: '@startuml',
  kind: monaco.languages.CompletionItemKind.Snippet,
  insertText: '@startuml\n${1:Title}\n\n$0\n@enduml',
  insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet
}
```

### 2. 실시간 코드 검증 시스템

#### 2.1 구문 검증 기능
- **구조 검사**: @startuml/@enduml 쌍 확인
- **균형 검사**: 중괄호, 소괄호 균형
- **문자열 검사**: 닫히지 않은 문자열 감지
- **화살표 문법**: 올바른 화살표 패턴 검증

#### 2.2 검증 오류 표시
```javascript
const validateCode = async (code) => {
  const errors = [];
  
  // 기본 구조 검사
  if (!hasStart) {
    errors.push({
      severity: 'error',
      message: '@startuml로 다이어그램을 시작해야 합니다.',
      startLineNumber: 1,
      startColumn: 1
    });
  }
  
  // Monaco 에디터에 마커 설정
  editor.getModel().deltaDecorations([], errors.map(error => ({
    range: { /* 오류 위치 */ },
    options: {
      className: 'editor-error-line',
      hoverMessage: { value: error.message }
    }
  })));
};
```

### 3. 사용자 경험 향상

#### 3.1 에디터 기능
- **전체화면 모드**: F11 키 또는 버튼 클릭
- **실시간 검증**: 코드 입력 시 즉시 오류 표시
- **키보드 단축키**: Ctrl+S (저장), Ctrl+D (포맷팅), Ctrl+H (찾기/바꾸기)
- **문서 포맷팅**: 자동 들여쓰기 및 코드 정리

#### 3.2 검증 패널
```javascript
// 검증 오류 패널
<div className="validation-panel">
  {validationErrors.map((error, index) => (
    <div 
      className={`validation-item ${error.severity}`}
      onClick={() => {
        // 오류 위치로 커서 이동
        editor.setPosition({
          lineNumber: error.startLineNumber,
          column: error.startColumn
        });
      }}
    >
      <AlertCircle size={14} />
      <div className="validation-content">
        <div className="validation-message">{error.message}</div>
        <div className="validation-location">
          줄 {error.startLineNumber}, 열 {error.startColumn}
        </div>
      </div>
    </div>
  ))}
</div>
```

#### 3.3 상태바 정보
- **파일 정보**: 이름, 크기, 변경 상태
- **검증 상태**: 오류/경고 개수, 정상 상태
- **저장 시간**: 마지막 저장 시각
- **인코딩 정보**: UTF-8, PlantUML 모드

### 4. 파일 시스템 연동

#### 4.1 파일 저장/불러오기
```javascript
const handleFileSave = async (code) => {
  try {
    if (currentFile) {
      // 기존 파일 업데이트
      await fileSystemAPI.updateFile(currentFile.path, code);
    } else {
      // 새 파일 생성
      const fileName = prompt('파일 이름:', 'new-diagram.puml');
      const newFile = await fileSystemAPI.createFile({
        name: fileName,
        content: code
      });
    }
    setIsDirty(false);
    setLastSaved(new Date());
  } catch (error) {
    alert('파일 저장에 실패했습니다.');
  }
};
```

#### 4.2 변경 사항 추적
- **Dirty State**: 저장되지 않은 변경사항 표시
- **자동 저장**: 선택적 자동 저장 기능
- **나가기 확인**: beforeunload 이벤트로 확인

### 5. 통합 컴포넌트 업데이트

#### 5.1 Header 컴포넌트 확장
```javascript
const Header = ({ 
  theme, onThemeToggle, isOnline, 
  currentFile, isDirty, validationErrors 
}) => {
  return (
    <header className="header">
      <div className="header-left">
        <div className="logo">
          <Monitor size={24} />
          <span>PlantUMLMCP</span>
        </div>
        
        <div className="file-info">
          {currentFile && (
            <span className="current-file">
              {currentFile.name}
              {isDirty && <span className="dirty-indicator">•</span>}
            </span>
          )}
        </div>
        
        <div className="validation-summary">
          {/* 검증 상태 표시 */}
        </div>
      </div>
    </header>
  );
};
```

#### 5.2 StatusBar 컴포넌트 확장
- **파일 상태**: 이름, 크기, 변경 여부
- **검증 결과**: 오류/경고 개수
- **저장 정보**: 마지막 저장 시간
- **연결 상태**: 온라인/오프라인

### 6. CSS 스타일링

#### 6.1 에디터 전용 스타일
```css
.code-editor {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.code-editor.fullscreen {
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  z-index: 1000;
}

.editor-error-line {
  background-color: rgba(255, 0, 0, 0.1);
  border-bottom: 2px wavy var(--danger-color);
}

.validation-panel {
  max-height: 200px;
  overflow-y: auto;
  background-color: var(--bg-tertiary);
}
```

#### 6.2 반응형 및 접근성
- **모바일 최적화**: 터치 친화적 버튼 크기
- **키보드 내비게이션**: 모든 기능 키보드 접근 가능
- **고대비 모드**: 시각 장애인 지원
- **모션 감소**: prefers-reduced-motion 준수

### 7. 테스트 구현

#### 7.1 단위 테스트
```javascript
describe('CodeEditor Component', () => {
  test('renders code editor with header');
  test('calls onChange when editor content changes');
  test('shows validation errors when present');
  test('handles code validation for missing start tag');
  test('toggles fullscreen mode');
  test('calls onSave when save button is clicked');
});
```

### 8. 성과 및 특징

#### 8.1 고급 에디터 기능
- ✅ Monaco Editor 완전 통합
- ✅ PlantUML 전용 언어 지원
- ✅ 실시간 문법 검증
- ✅ 지능형 자동완성
- ✅ 코드 포맷팅

#### 8.2 사용자 경험
- ✅ 직관적인 UI/UX
- ✅ 키보드 단축키 지원
- ✅ 전체화면 모드
- ✅ 검증 오류 시각화
- ✅ 파일 상태 추적

#### 8.3 확장성
- ✅ API 연동 준비
- ✅ 플러그인 아키텍처
- ✅ 테마 시스템
- ✅ 다국어 지원 기반

### 9. 다음 단계 연계

#### 9.1 다이어그램 뷰어 연동
- 실시간 렌더링 트리거
- 에러 상태 공유
- 줌/팬 연동

#### 9.2 AI 기능 연동 준비
- 코드 컨텍스트 제공
- AI 제안 표시 영역
- 자동 생성 코드 삽입

## 기술적 도전과 해결

### 1. Monaco Editor 언어 등록
**문제**: PlantUML 언어가 기본 지원되지 않음

**해결**: 
```javascript
// 사용자 정의 언어 등록
monaco.languages.register({ id: 'plantuml' });
monaco.languages.setMonarchTokensProvider('plantuml', {
  // 상세한 토큰 정의
});
```

### 2. 실시간 검증 성능
**문제**: 코드 변경 시마다 검증으로 인한 성능 저하

**해결**: 디바운싱 적용 및 비동기 처리
```javascript
const debouncedValidation = useCallback(
  debounce(validateCode, 300),
  [validateCode]
);
```

### 3. 컴포넌트 간 상태 동기화
**문제**: 에디터, 헤더, 상태바 간 상태 공유

**해결**: App 컴포넌트에서 중앙 상태 관리
```javascript
// App.jsx에서 모든 상태 관리
const [validationErrors, setValidationErrors] = useState([]);
const [isDirty, setIsDirty] = useState(false);
const [lastSaved, setLastSaved] = useState(null);
```

## 향후 개선 계획

### 1. 단기 개선
- [ ] 코드 접기/펼치기 기능
- [ ] 미니맵 옵션
- [ ] 더 많은 키보드 단축키

### 2. 중기 개선
- [ ] AI 기반 코드 제안
- [ ] 실시간 협업 기능
- [ ] 고급 검색/바꾸기

### 3. 장기 개선
- [ ] 플러그인 시스템
- [ ] 사용자 정의 테마
- [ ] 매크로 기능

## 결론

CodeEditor 컴포넌트는 PlantUMLMCP의 핵심 편집 인터페이스로서 다음을 달성했습니다:

1. **전문적인 코드 편집 환경**: Monaco Editor 기반의 고급 기능
2. **PlantUML 특화 지원**: 전용 문법 하이라이팅 및 자동완성
3. **실시간 검증**: 즉시적인 오류 피드백
4. **완전한 통합**: 다른 컴포넌트와의 원활한 연동

이는 다음 작업인 다이어그램 뷰어와의 실시간 연동을 위한 견고한 기반을 제공합니다.

---

**작성자**: Claude Sonnet 4  
**검토자**: Foxywolf  
**다음 검토일**: 다이어그램 뷰어 컴포넌트 완성 후
