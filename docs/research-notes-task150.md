# React.js 프론트엔드 구현 연구 노트

## 📅 작업 날짜: 2025-06-02
## 🎯 Task: React.js 프로젝트 초기화 (Task 150)

---

## 🚀 구현 완료 사항

### 1. **Vite 기반 React 프로젝트 생성**
- **기술 스택**: React 19.1.0 + Vite 6.3.5
- **개발 서버**: http://localhost:5173
- **빌드 도구**: Vite (빠른 개발 경험)
- **모듈 시스템**: ES6 Modules

### 2. **핵심 패키지 설치**
```json
{
  "@monaco-editor/react": "^4.7.0",    // 코드 편집기
  "axios": "^1.9.0",                   // HTTP 클라이언트
  "lucide-react": "^0.511.0",          // 아이콘 라이브러리
  "react-resizable-panels": "^3.0.2"   // 패널 리사이징
}
```

### 3. **컴포넌트 아키텍처 구현**

#### **3-1. 메인 App 컴포넌트**
- **파일**: `src/App.jsx`
- **기능**: 
  - 3-패널 레이아웃 구성
  - 전역 상태 관리 (테마, 온라인 상태)
  - 컴포넌트 간 데이터 흐름 제어

#### **3-2. Header 컴포넌트**
- **파일**: `src/components/Header.jsx`
- **기능**:
  - 로고 및 애플리케이션 제목
  - 온라인/오프라인 상태 표시
  - 다크/라이트 테마 토글 버튼

#### **3-3. FileExplorer 컴포넌트** 
- **파일**: `src/components/FileExplorer.jsx`
- **기능**:
  - 파일 트리 구조 표시
  - 폴더 확장/축소
  - 예제 파일 제공 (sequence, class 다이어그램)
  - 파일 선택 및 새 파일 생성 준비

#### **3-4. CodeEditor 컴포넌트**
- **파일**: `src/components/CodeEditor.jsx`
- **기능**:
  - Monaco Editor 통합
  - PlantUML 언어 지원 (구문 강조, 자동완성)
  - 실시간 코드 편집
  - 테마 연동 (라이트/다크 모드)

#### **3-5. DiagramViewer 컴포넌트**
- **파일**: `src/components/DiagramViewer.jsx`
- **기능**:
  - PlantUML 렌더링 결과 표시
  - 줌 인/아웃 기능
  - SVG 다운로드 기능
  - 로딩/에러 상태 처리

#### **3-6. StatusBar 컴포넌트**
- **파일**: `src/components/StatusBar.jsx`
- **기능**:
  - 현재 파일 정보 표시
  - 연결 상태 표시
  - 코드 길이 표시

### 4. **API 클라이언트 서비스**
- **파일**: `src/services/apiClient.js`
- **기능**:
  - Axios 기반 HTTP 클라이언트
  - 요청/응답 인터셉터
  - PlantUML 렌더링 API 연동
  - 파일 업로드/다운로드 API
  - 에러 핸들링

### 5. **스타일링 시스템**
- **파일**: `src/App.css`
- **특징**:
  - CSS 변수 기반 테마 시스템
  - 라이트/다크 모드 지원
  - 반응형 레이아웃
  - 컴포넌트별 스타일 분리

---

## 🎨 UI/UX 설계 원칙

### **레이아웃 구조**
```
┌─────────────────────────────────────────┐
│                Header                   │
├─────────┬─────────────┬─────────────────┤
│   File  │    Code     │    Diagram      │
│Explorer │   Editor    │    Viewer       │
│ (20%)   │   (50%)     │    (30%)        │
├─────────┴─────────────┴─────────────────┤
│              Status Bar                 │
└─────────────────────────────────────────┘
```

### **색상 시스템**
- **라이트 테마**: 화이트 기반, 블루 악센트
- **다크 테마**: 그레이 기반, 블루 악센트
- **상태 색상**: 성공(그린), 에러(레드), 경고(오렌지)

### **인터랙션 패턴**
- **리사이저블 패널**: 사용자가 패널 크기 조정 가능
- **실시간 미리보기**: 코드 변경 시 즉시 다이어그램 업데이트
- **반응형**: 모바일/태블릿 환경 지원

---

## 🔧 기술적 구현 세부사항

### **1. Monaco Editor 통합**
```javascript
// PlantUML 언어 정의
monaco.languages.register({ id: 'plantuml' });

// 구문 강조 규칙
monaco.languages.setMonarchTokensProvider('plantuml', {
  tokenizer: {
    root: [
      [/@startuml|@enduml/, 'keyword'],
      [/participant|actor/, 'type'],
      [/->|-->/, 'operator'],
      // ... 추가 규칙
    ]
  }
});
```

### **2. 상태 관리 패턴**
```javascript
// 전역 상태 (App.jsx)
const [plantUMLCode, setPlantUMLCode] = useState();
const [currentFile, setCurrentFile] = useState();
const [theme, setTheme] = useState('light');
const [isOnline, setIsOnline] = useState(navigator.onLine);
```

### **3. API 연동 아키텍처**
```javascript
// 백엔드 API 베이스 URL
const API_BASE_URL = 'http://127.0.0.1:8000';

// 렌더링 API 호출
const response = await apiClient.renderPlantUML(plantUMLCode);
```

---

## 📦 패키지 관리

### **프로젝트 루트 package.json**
```json
{
  "scripts": {
    "dev": "concurrently \"npm run dev:backend\" \"npm run dev:frontend\"",
    "dev:backend": "cd backend && python main.py",
    "dev:frontend": "cd frontend && npm run dev"
  }
}
```

### **환경 변수 (.env)**
```bash
VITE_API_URL=http://127.0.0.1:8000
VITE_APP_MODE=development
VITE_PLANTUML_SERVER_URL=http://www.plantuml.com/plantuml
```

---

## ✅ 테스트 결과

### **개발 서버 실행 확인**
- ✅ React 개발 서버: http://localhost:5173
- ✅ FastAPI 백엔드: http://127.0.0.1:8000
- ✅ 3-패널 레이아웃 렌더링
- ✅ 테마 토글 기능
- ✅ Monaco Editor 로딩

### **컴포넌트 렌더링 검증**
- ✅ Header 컴포넌트 표시
- ✅ FileExplorer 파일 트리
- ✅ CodeEditor Monaco 통합
- ✅ DiagramViewer 플레이스홀더
- ✅ StatusBar 정보 표시

---

## 🔮 다음 단계 작업 계획

### **즉시 구현 필요**
1. **PlantUML 렌더링 API 완성** (Task 155)
2. **파일 시스템 연동** (Task 156)
3. **실시간 다이어그램 미리보기** (Task 163)

### **고도화 작업**
1. **오류 처리 강화** (Task 165)
2. **파일 내보내기 기능** (Task 166)
3. **성능 최적화** (디바운싱, 메모이제이션)

---

## 🚨 주의사항 및 이슈

### **해결된 이슈**
- ✅ React 19 호환성: react-split-pane → react-resizable-panels 변경
- ✅ Monaco Editor 통합: @monaco-editor/react 사용
- ✅ 패키지 버전 충돌: package.json 의존성 조정

### **향후 고려사항**
- 🔄 PlantUML 서버 연동 시 CORS 처리
- 🔄 대용량 다이어그램 렌더링 성능
- 🔄 오프라인 모드에서의 기능 제한

---

## 📊 성과 지표

### **개발 진척도**
- ✅ React 프로젝트 구조: 100%
- ✅ 기본 컴포넌트: 100%
- ✅ 레이아웃 시스템: 100%
- ✅ 테마 시스템: 100%
- 🔄 API 연동: 30% (구조만 완성)

### **코드 품질**
- **컴포넌트 수**: 6개
- **총 코드 라인**: ~800줄
- **TypeScript 적용**: 예정
- **테스트 커버리지**: 향후 구현

---

**🎯 결론**: React.js 프론트엔드의 기본 구조가 완성되었으며, PlantUML 편집을 위한 모든 UI 컴포넌트가 준비되었습니다. 다음 단계에서는 백엔드 API와의 실제 연동을 통해 완전한 기능을 구현할 예정입니다.
