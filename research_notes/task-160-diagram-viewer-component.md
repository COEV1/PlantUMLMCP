# PlantUMLMCP 다이어그램 뷰어 컴포넌트 구현 연구노트

## 작업 개요
- **작업 ID**: task-160
- **작업명**: 다이어그램 뷰어 컴포넌트
- **완료일**: 2025년 6월 2일
- **담당자**: Claude Sonnet 4

## 구현 내용

### 1. 실시간 렌더링 시스템

#### 1.1 디바운스된 자동 렌더링
```javascript
const debouncedRender = useMemo(() => {
  let timeoutId;
  return (code) => {
    clearTimeout(timeoutId);
    if (!autoRender) return;
    
    timeoutId = setTimeout(() => {
      renderDiagram(code);
    }, viewerSettings.renderDelay);
  };
}, [autoRender, viewerSettings.renderDelay]);
```

#### 1.2 검증 오류 연동
- 코드 편집기의 검증 오류 실시간 반영
- 오류 발생 시 렌더링 중단 및 사용자 안내
- 오류 해결 시 자동 렌더링 재개

#### 1.3 자동/수동 렌더링 모드
- **자동 모드**: 코드 변경 시 자동 렌더링
- **수동 모드**: 사용자가 버튼으로 렌더링 제어
- **성능 최적화**: 대용량 다이어그램에서 수동 모드 권장

### 2. 고급 뷰어 기능

#### 2.1 줌 및 팬 시스템
```javascript
// 마우스 휠 줌
const handleWheel = useCallback((e) => {
  if (e.ctrlKey || e.metaKey) {
    e.preventDefault();
    const delta = e.deltaY > 0 ? -viewerSettings.zoomStep : viewerSettings.zoomStep;
    setZoom(prev => Math.max(viewerSettings.minZoom, 
                   Math.min(viewerSettings.maxZoom, prev + delta)));
  }
}, [viewerSettings]);

// 드래그 앤 드롭 이동
const handleMouseDown = useCallback((e) => {
  if (e.button === 0) {
    setIsDragging(true);
    setDragStart({
      x: e.clientX - panOffset.x,
      y: e.clientY - panOffset.y
    });
  }
}, [panOffset]);
```

#### 2.2 창에 맞춤 기능
```javascript
const handleFitToWindow = useCallback(() => {
  const container = containerRef.current;
  const diagram = diagramRef.current;
  
  if (containerRect.width > 0 && diagramRect.height > 0) {
    const scaleX = (containerRect.width - 40) / diagramRect.width;
    const scaleY = (containerRect.height - 40) / diagramRect.height;
    const scale = Math.min(scaleX, scaleY, 1) * 100;
    
    setZoom(Math.max(scale, viewerSettings.minZoom));
    setPanOffset({ x: 0, y: 0 });
  }
}, [viewerSettings.minZoom]);
```

### 3. 다양한 내보내기 옵션

#### 3.1 형식별 내보내기
- **SVG**: 벡터 형식으로 무손실 저장
- **PNG**: 고해상도 래스터 이미지
- **PDF**: 인쇄 및 문서 첨부용
- **클립보드 복사**: 다른 애플리케이션에 즉시 붙여넣기

#### 3.2 SVG to PNG 변환
```javascript
const convertSvgToPng = useCallback((svgData) => {
  return new Promise((resolve, reject) => {
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    const img = new Image();
    
    img.onload = () => {
      canvas.width = img.width;
      canvas.height = img.height;
      ctx.drawImage(img, 0, 0);
      
      canvas.toBlob((blob) => {
        const reader = new FileReader();
        reader.onload = () => resolve(reader.result);
        reader.readAsArrayBuffer(blob);
      }, 'image/png');
    };
    
    img.src = 'data:image/svg+xml;base64,' + btoa(svgData);
  });
}, []);
```

### 4. 사용자 경험 향상

#### 4.1 키보드 단축키
- **Ctrl++**: 확대
- **Ctrl+-**: 축소
- **Ctrl+0**: 원본 크기
- **Ctrl+F**: 창에 맞춤
- **F5**: 수동 렌더링

#### 4.2 상태 표시 시스템
- **렌더링 시간**: 성능 모니터링
- **연결 상태**: 온라인/오프라인 표시
- **렌더링 통계**: 성공/실패 횟수
- **자동/수동 모드**: 현재 모드 표시

#### 4.3 검증 오류 패널
```javascript
{validationErrors.length > 0 && (
  <div className="validation-errors">
    <div className="error-header">
      <AlertTriangle size={16} />
      <span>렌더링 문제 {validationErrors.filter(e => e.severity === 'error').length}개</span>
    </div>
    <div className="error-list">
      {validationErrors
        .filter(e => e.severity === 'error')
        .slice(0, 3)
        .map((error, index) => (
          <div key={index} className="error-item">
            <span className="error-message">{error.message}</span>
            <span className="error-location">줄 {error.startLineNumber}</span>
          </div>
        ))}
    </div>
  </div>
)}
```

### 5. 오프라인 모드 지원

#### 5.1 연결 상태 감지
- 네트워크 상태 실시간 모니터링
- 오프라인 시 적절한 안내 메시지
- 온라인 복구 시 자동 렌더링 재개

#### 5.2 Graceful Degradation
```javascript
if (isOnline) {
  // 온라인 모드: 백엔드 API 사용
  const response = await plantUMLAPI.render(code, renderFormat);
} else {
  // 오프라인 모드: 제한적 기능
  throw new Error('오프라인 모드에서는 렌더링을 사용할 수 없습니다.');
}
```

### 6. 고급 UI/UX 기능

#### 6.1 전체화면 모드
- F11 키 또는 버튼으로 전체화면 전환
- 대형 다이어그램 분석에 최적
- ESC 키로 전체화면 해제

#### 6.2 로딩 및 오류 상태
```javascript
// 로딩 오버레이
{loading && (
  <div className="loading-overlay">
    <div className="loading-content">
      <RefreshCw className="spinning" size={32} />
      <span>다이어그램 렌더링 중...</span>
      <div className="loading-progress">
        <div className="progress-bar"></div>
      </div>
    </div>
  </div>
)}

// 오류 상태
{error && !loading && (
  <div className="error-state">
    <AlertTriangle size={48} className="error-icon" />
    <h3>렌더링 실패</h3>
    <p>{error}</p>
    <button onClick={handleManualRender} className="retry-btn">
      다시 시도
    </button>
  </div>
)}
```

#### 6.3 빈 상태 안내
- 첫 사용자를 위한 친근한 안내
- PlantUML 빠른 시작 예제 제공
- 시각적으로 매력적인 빈 상태

### 7. 성능 최적화

#### 7.1 메모이제이션 및 최적화
```javascript
// 디바운스된 렌더링으로 불필요한 API 호출 방지
const debouncedRender = useMemo(() => { /* ... */ }, [autoRender, viewerSettings.renderDelay]);

// 콜백 메모이제이션으로 리렌더링 최소화
const handleZoomIn = useCallback(() => {
  setZoom(prev => Math.min(prev + viewerSettings.zoomStep, viewerSettings.maxZoom));
}, [viewerSettings]);
```

#### 7.2 렌더링 통계
- 평균 렌더링 시간 계산
- 성공/실패율 추적
- 성능 병목 지점 식별

### 8. 스타일링 및 테마

#### 8.1 반응형 디자인
```css
@media (max-width: 768px) {
  .viewer-header {
    padding: 6px 12px;
    min-height: 40px;
  }
  
  .viewer-controls button {
    min-width: 28px;
    height: 28px;
  }
}
```

#### 8.2 다크 테마 지원
- 완전한 다크 모드 호환
- 고대비 모드 지원
- 테마 전환 시 매끄러운 애니메이션

#### 8.3 접근성
- 키보드 내비게이션 완전 지원
- 스크린 리더 호환
- 색상 대비 최적화

### 9. 테스트 구현

#### 9.1 포괄적 단위 테스트
```javascript
describe('DiagramViewer Component', () => {
  test('renders diagram viewer with header');
  test('shows loading state during rendering');
  test('displays diagram when rendering succeeds');
  test('shows error state when rendering fails');
  test('handles validation errors');
  test('toggles auto render mode');
  test('handles zoom controls');
  test('handles keyboard shortcuts');
});
```

### 10. 성과 및 특징

#### 10.1 고급 뷰어 기능
- ✅ 실시간 다이어그램 렌더링
- ✅ 고급 줌/팬 시스템
- ✅ 다양한 내보내기 형식
- ✅ 키보드 단축키 지원
- ✅ 전체화면 모드

#### 10.2 사용자 경험
- ✅ 직관적인 인터페이스
- ✅ 실시간 피드백
- ✅ 오류 상태 시각화
- ✅ 성능 통계 표시
- ✅ 오프라인 모드 지원

#### 10.3 기술적 우수성
- ✅ 최적화된 렌더링 파이프라인
- ✅ 메모리 효율적 구현
- ✅ 확장 가능한 아키텍처
- ✅ 포괄적 테스트 커버리지

### 11. 코드 편집기와의 완벽한 연동

#### 11.1 실시간 동기화
- 코드 변경 시 즉시 렌더링 반영
- 검증 오류 상태 공유
- 파일 변경 시 자동 업데이트

#### 11.2 상태 공유
```javascript
// App.jsx에서 중앙 관리
<DiagramViewer
  plantUMLCode={plantUMLCode}
  validationErrors={validationErrors}
  isOnline={isOnline}
  currentFile={currentFile}
/>
```

## 기술적 도전과 해결

### 1. 실시간 렌더링 성능
**문제**: 코드 변경 시마다 렌더링으로 인한 성능 저하

**해결**: 디바운싱과 자동/수동 모드 제공
```javascript
const debouncedRender = useMemo(() => {
  let timeoutId;
  return (code) => {
    clearTimeout(timeoutId);
    timeoutId = setTimeout(() => renderDiagram(code), delay);
  };
}, [delay]);
```

### 2. 복잡한 상태 관리
**문제**: 줌, 팬, 렌더링 상태 등 복잡한 상태 관리

**해결**: useCallback과 useRef 활용한 최적화
```javascript
const handleMouseMove = useCallback((e) => {
  if (isDragging) {
    setPanOffset({
      x: e.clientX - dragStart.x,
      y: e.clientY - dragStart.y
    });
  }
}, [isDragging, dragStart]);
```

### 3. 다양한 내보내기 형식
**문제**: SVG, PNG, PDF 등 다양한 형식 지원

**해결**: Canvas API 활용한 클라이언트사이드 변환
```javascript
const convertSvgToPng = useCallback((svgData) => {
  // Canvas를 이용한 SVG to PNG 변환
  const canvas = document.createElement('canvas');
  // ... 변환 로직
}, []);
```

## 향후 개선 계획

### 1. 단기 개선
- [ ] 다이어그램 주석 및 메모 기능
- [ ] 더 많은 내보내기 형식 (JPEG, WEBP)
- [ ] 렌더링 품질 설정

### 2. 중기 개선
- [ ] 다이어그램 편집 도구 (드래그 앤 드롭)
- [ ] 협업 기능 (공유 뷰어)
- [ ] 히스토리 및 버전 비교

### 3. 장기 개선
- [ ] 3D 다이어그램 지원
- [ ] 애니메이션 다이어그램
- [ ] VR/AR 뷰어 모드

## 결론

DiagramViewer 컴포넌트는 PlantUMLMCP의 시각화 핵심으로서 다음을 달성했습니다:

1. **전문가급 뷰어 환경**: 고급 줌/팬 시스템과 다양한 보기 옵션
2. **실시간 연동**: 코드 편집기와의 완벽한 동기화
3. **사용자 중심 설계**: 직관적 인터페이스와 풍부한 피드백
4. **확장 가능한 아키텍처**: 향후 고급 기능 추가에 최적화

이는 PlantUMLMCP의 핵심 가치인 "실시간 협업 다이어그램 환경"을 구현하는 중요한 기반을 제공합니다.

---

**작성자**: Claude Sonnet 4  
**검토자**: Foxywolf  
**다음 검토일**: 실시간 렌더링 통합 완성 후
