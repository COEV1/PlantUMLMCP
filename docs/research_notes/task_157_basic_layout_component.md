# PlantUMLMCP 개발 연구노트 - Task 157: 기본 레이아웃 컴포넌트

## 작업 정보
- **Task ID**: Task 157
- **작업명**: 기본 레이아웃 컴포넌트
- **완료일**: 2025년 6월 2일
- **담당자**: Claude Sonnet 4 & Foxywolf

## 작업 개요
PlantUMLMCP 웹 애플리케이션의 3-패널 레이아웃 구조를 생성하고 개선했습니다. 파일 탐색기, 코드 편집기, 다이어그램 뷰어를 포함하는 사용자 친화적인 인터페이스를 구현했습니다.

## 구현된 기능

### 1. 핵심 레이아웃 구조
```javascript
// Layout.jsx - 3-패널 구조
<PanelGroup direction="horizontal">
  <Panel> {/* 파일 탐색기 */} </Panel>
  <PanelResizeHandle />
  <Panel> {/* 코드 편집기 */} </Panel>
  <PanelResizeHandle />
  <Panel> {/* 다이어그램 뷰어 */} </Panel>
</PanelGroup>
```

### 2. 레이아웃 컴포넌트 특징
- **모듈화**: Layout 컴포넌트를 별도 파일로 분리
- **유연성**: props를 통한 패널 크기 커스터마이징
- **재사용성**: 다양한 패널 컴포넌트를 Props로 전달

### 3. 패널 크기 설정
```javascript
defaultSizes={{ left: 22, center: 48, right: 30 }}
minSizes={{ left: 15, center: 35, right: 20 }}
maxSizes={{ left: 35, center: 65, right: 50 }}
```

### 4. 키보드 단축키
- **Ctrl/Cmd + B**: 파일 탐색기 패널 토글
- **Ctrl/Cmd + D**: 다이어그램 뷰어 패널 토글
- 이벤트 리스너를 통한 전역 키보드 이벤트 처리

### 5. 접근성 개선
- ARIA 레이블 및 role 속성 적용
- 키보드 네비게이션 지원
- 스크린 리더 호환성
- 포커스 관리 개선

## 기술적 구현 세부사항

### 라이브러리 사용
- **react-resizable-panels**: 패널 크기 조절 기능
- **React Hooks**: useState, useEffect, useCallback 사용
- **CSS Variables**: 테마 시스템 지원

### 상태 관리
```javascript
const [panelSizes, setPanelSizes] = useState(defaultSizes);
const [isLeftPanelCollapsed, setIsLeftPanelCollapsed] = useState(false);
const [isRightPanelCollapsed, setIsRightPanelCollapsed] = useState(false);
```

### 반응형 디자인
```css
@media (max-width: 768px) {
  .panel-group {
    flex-direction: column;
  }
  
  .panel-resize-handle.horizontal {
    width: auto;
    height: 2px;
    cursor: row-resize;
  }
}
```

## App.jsx 개선
- Layout 컴포넌트 도입으로 코드 가독성 향상
- 패널별 컴포넌트를 props로 전달하는 구조
- 레이아웃 변경 이벤트 핸들링 준비

## 백엔드 연동 확인

### 서버 실행 현황
- **프론트엔드**: http://localhost:5175/ (Vite 개발 서버)
- **백엔드**: http://127.0.0.1:8888/ (FastAPI 서버)

### API 테스트 결과
```bash
# 헬스체크
curl http://127.0.0.1:8888/
# 응답: {"message":"PlantUMLMCP Backend API","version":"1.0.0","status":"running"}

# PlantUML 렌더링 테스트
curl -X POST http://127.0.0.1:8888/api/plantuml/render \
  -H "Content-Type: application/json" \
  -d '{"code":"@startuml\nAlice -> Bob: Hello\n@enduml","format":"svg"}'
# 성공: SVG 다이어그램 반환
```
### 2. Import 경로 문제
- **문제**: FastAPI 상대 import 오류
- **해결**: sys.path 조정으로 모듈 경로 설정
```python
import sys
from pathlib import Path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))
```

### 3. 파일 크기 제한
- **문제**: 파일이 50줄 제한을 초과
- **해결**: 코드를 여러 chunk로 분할하여 작성

## 다음 단계 준비
- 파일 탐색기 컴포넌트 구현 (Task 158)
- Monaco Editor 통합 (Task 159)
- 다이어그램 뷰어 개선 (Task 160)
- API 연동 서비스 구현 (Task 161)

## 테스트 결과
- ✅ 3-패널 레이아웃 정상 표시
- ✅ 패널 크기 조절 기능 동작
- ✅ 키보드 단축키 정상 작동
- ✅ 백엔드 API 연동 확인
- ✅ 반응형 디자인 동작
- ✅ 다크/라이트 테마 전환

## 성과 및 의의
1. **사용자 경험**: 직관적이고 효율적인 3-패널 인터페이스 제공
2. **접근성**: 키보드 사용자 및 보조 기술 사용자 지원
3. **확장성**: 모듈화된 구조로 향후 기능 추가 용이
4. **성능**: 적절한 상태 관리와 이벤트 처리
5. **호환성**: 다양한 화면 크기 및 디바이스 지원

이 레이아웃 컴포넌트는 PlantUMLMCP 애플리케이션의 기초가 되는 중요한 구성 요소로, 사용자가 파일 관리, 코드 편집, 다이어그램 확인을 효율적으로 수행할 수 있는 환경을 제공합니다.

---

**작업 완료**: 2025년 6월 2일  
**다음 작업**: Task 158 - 파일 탐색기 컴포넌트 구현
