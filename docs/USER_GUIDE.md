# PlantUMLMCP 사용법 가이드

## 🚀 빠른 시작

### 1. 첫 번째 다이어그램 만들기

1. **브라우저에서 접속**: http://localhost:5173
2. **새 파일 생성**: `Ctrl+N` 또는 좌측 패널의 "New File" 버튼 클릭
3. **PlantUML 코드 입력**:
```plantuml
@startuml
Alice -> Bob: Hello Bob!
Bob -> Alice: Hello Alice!
@enduml
```
4. **실시간 미리보기**: 오른쪽 패널에서 다이어그램 자동 생성 확인
5. **파일 저장**: `Ctrl+S` 또는 "File > Save" 메뉴

### 2. 기본 인터페이스 이해

```
┌─────────────────┬──────────────────┬─────────────────┐
│   파일 탐색기    │    코드 편집기     │   다이어그램     │
│                │                 │    미리보기      │
│ • 파일 목록     │ • 코드 입력       │ • 실시간 렌더링  │
│ • 새 파일 생성  │ • 문법 하이라이팅  │ • 확대/축소     │
│ • 파일 업로드   │ • 자동완성       │ • 내보내기      │
│ • 프로젝트 관리 │ • 오류 표시      │ • 테마 전환     │
└─────────────────┴──────────────────┴─────────────────┘
```

**📋 현재 구현 상태:**
- ✅ **기본 버전**: 기본적인 3-패널 레이아웃과 코드 입력 기능
- 🚧 **고급 기능**: Monaco Editor, 실시간 렌더링 등은 개발 중 (App.jsx에 구현)
- 📦 **현재 사용**: App_simple.jsx (안정적인 기본 기능)
- 🔄 **전환 방법**: main.jsx에서 import 경로 변경으로 고급 기능 활성화 가능

## 📝 기본 기능

### 파일 관리

#### 새 파일 생성
- **방법 1**: `Ctrl+N` 키보드 단축키
- **방법 2**: 좌측 패널 "New File" 버튼
- **방법 3**: 메뉴 "File > New"

#### 파일 열기
- **방법 1**: `Ctrl+O` 키보드 단축키
- **방법 2**: 좌측 패널에서 파일 클릭
- **방법 3**: 파일 드래그 앤 드롭

#### 파일 저장
- **방법 1**: `Ctrl+S` 키보드 단축키
- **방법 2**: 메뉴 "File > Save"
- **자동 저장**: 편집 후 3초 자동 저장 (설정 가능)

#### 파일 업로드
```bash
# 지원 형식
.puml, .plantuml, .pu, .txt

# 업로드 방법
1. 드래그 앤 드롭
2. "Upload File" 버튼
3. Ctrl+U 단축키
```

### 코드 편집

#### 문법 하이라이팅
- **PlantUML 키워드**: 파란색 강조
- **문자열**: 초록색 표시
- **주석**: 회색 표시
- **오류**: 빨간색 밑줄

#### 자동완성
```plantuml
# 타입하면 자동완성 제안
@star -> @startuml 자동완성
parti -> participant 자동완성
acti -> activate 자동완성
```

#### 코드 폴딩
- **사용법**: 줄 번호 옆 `▼` 아이콘 클릭
- **범위**: @startuml ~ @enduml 블록 단위
- **단축키**: `Ctrl+Shift+[` (접기), `Ctrl+Shift+]` (펼치기)

### 실시간 렌더링

**📋 현재 구현 상태:**
- 🚧 **고급 버전** (App.jsx): 자동 렌더링 기능 구현됨
- 📦 **기본 버전** (App_simple.jsx): 수동 API 호출을 통한 렌더링
- 🔄 **API 연동**: 백엔드 PlantUML 렌더링 엔진 정상 동작

#### 렌더링 모드 (고급 버전에서 지원)
- **자동 모드** (기본): 코드 변경 시 자동 렌더링 (500ms 지연)
- **수동 모드**: "Render" 버튼 클릭 시에만 렌더링
- **전환**: 우측 상단 "Auto/Manual" 토글

#### 기본 버전에서의 렌더링
- **API 엔드포인트**: `/api/plantuml/render`로 직접 호출 가능
- **테스트 방법**: `/api/plantuml/test`로 엔진 상태 확인

#### 렌더링 형식
```bash
# 지원 형식
• SVG (기본): 벡터 이미지, 확대/축소 무손실
• PNG: 래스터 이미지, 고정 해상도  
• TXT: 텍스트 기반 ASCII 아트
```

#### 미리보기 제어
- **확대/축소**: 마우스 휠 또는 `+`/`-` 버튼
- **초기화**: "Fit to Screen" 버튼
- **전체화면**: 다이어그램 더블클릭

## 🎨 고급 기능

### 테마 시스템

#### 테마 전환
- **방법**: 우측 상단 🌙/☀️ 아이콘 클릭
- **모드**: 
  - 라이트 모드: 밝은 배경
  - 다크 모드: 어두운 배경
- **자동 저장**: 선택한 테마 기억

#### 테마별 특징
```css
/* 라이트 모드 */
- 배경: 흰색 (#ffffff)
- 텍스트: 검은색 (#000000)  
- 강조: 파란색 (#007acc)

/* 다크 모드 */
- 배경: 어두운 회색 (#1e1e1e)
- 텍스트: 흰색 (#ffffff)
- 강조: 밝은 파란색 (#569cd6)
```

### 오류 처리 및 검증

#### 실시간 문법 검증
- **즉시 검증**: 타이핑과 동시에 문법 검사
- **오류 표시**: 문제 있는 줄에 빨간색 밑줄
- **오류 설명**: 마우스 오버 시 상세 설명

#### 문법 점수
```bash
# 점수 기준
100점: 완벽한 문법, 오류 없음
80-99점: 경미한 경고, 렌더링 가능  
60-79점: 중간 오류, 일부 렌더링 제한
0-59점: 심각한 오류, 렌더링 불가
```

#### 자동 수정 제안
- **일반적인 오류**: 자동 수정 제안 표시
- **적용 방법**: 제안 클릭하여 자동 적용
- **예시**: `@startum` → `@startuml` 수정 제안

### 다이어그램 내보내기

#### 기본 내보내기
```bash
# 단축키
Ctrl+E: 현재 형식으로 내보내기
Ctrl+Shift+E: 고급 내보내기 옵션

# 방법
1. 우측 상단 "Export" 버튼
2. 메뉴 "File > Export"
3. 키보드 단축키
```

#### 고급 내보내기 옵션
```json
{
  "format": "PNG",           // SVG, PNG, TXT, PDF
  "resolution": "300dpi",    // 72, 150, 300, 600
  "quality": "high",         // low, medium, high
  "background": "white",     // white, transparent, custom
  "scale": 2.0,             // 0.5 ~ 5.0
  "width": 1920,           // 픽셀 단위 (PNG만)
  "height": 1080           // 픽셀 단위 (PNG만)
}
```

## 📊 PlantUML 다이어그램 타입

### 1. 시퀀스 다이어그램
```plantuml
@startuml
participant User
participant System
participant Database

User -> System: 로그인 요청
System -> Database: 사용자 인증
Database -> System: 인증 결과
System -> User: 로그인 응답
@enduml
```

### 2. 클래스 다이어그램  
```plantuml
@startuml
class User {
  -String name
  -String email
  +login()
  +logout()
}

class System {
  +authenticate()
  +authorize()
}

User -> System: uses
@enduml
```

### 3. 유스케이스 다이어그램
```plantuml
@startuml
left to right direction
actor User
actor Admin

rectangle "시스템" {
  usecase "로그인" as UC1
  usecase "데이터 조회" as UC2
  usecase "관리자 기능" as UC3
}

User --> UC1
User --> UC2  
Admin --> UC3
@enduml
```

### 4. 활동 다이어그램
```plantuml
@startuml
start
:사용자 입력;
if (입력 유효?) then (yes)
  :데이터 처리;
  :결과 반환;
else (no)
  :오류 메시지;
endif
stop
@enduml
```

### 5. 컴포넌트 다이어그램
```plantuml
@startuml
[Frontend] as FE
[Backend] as BE  
[Database] as DB

FE -> BE: API 호출
BE -> DB: 데이터 조회
@enduml
```

## ⌨️ 키보드 단축키

### 파일 관리
```bash
Ctrl+N: 새 파일
Ctrl+O: 파일 열기
Ctrl+S: 파일 저장
Ctrl+U: 파일 업로드
```

### 편집 기능
```bash
Ctrl+Z: 실행 취소
Ctrl+Y: 다시 실행  
Ctrl+F: 찾기
Ctrl+H: 바꾸기
Ctrl+/: 주석 토글
```

### 다이어그램
```bash
Ctrl+E: 내보내기
Ctrl+Shift+E: 고급 내보내기
Ctrl+R: 강제 렌더링
Ctrl+1: SVG 모드
Ctrl+2: PNG 모드
Ctrl+3: TXT 모드
```

### 보기 옵션
```bash
F11: 전체화면
Ctrl++: 확대
Ctrl+-: 축소
Ctrl+0: 원본 크기
```

## 🔧 설정 및 커스터마이징

### 편집기 설정
```json
{
  "editor": {
    "fontSize": 14,
    "tabSize": 2,
    "wordWrap": true,
    "lineNumbers": true,
    "minimap": false,
    "autoSave": true,
    "autoSaveDelay": 3000
  }
}
```

### 렌더링 설정
```json
{
  "rendering": {
    "autoRender": true,
    "debounceDelay": 500,
    "defaultFormat": "SVG",
    "showGrid": false,
    "backgroundColor": "white"
  }
}
```

### 접근 방법
1. **설정 메뉴**: 우측 상단 ⚙️ 아이콘
2. **키보드**: `Ctrl+,` 단축키
3. **파일**: `settings.json` 직접 편집

## 🐛 문제 해결

### 일반적인 문제

#### 다이어그램이 렌더링되지 않음
```bash
# 원인 및 해결
1. 문법 오류: 좌측 오류 표시 확인
2. 네트워크 문제: 오프라인 모드 확인
3. 브라우저 캐시: Ctrl+F5로 새로고침
```

#### 파일 저장이 안됨
```bash
# 해결 방법
1. 브라우저 저장소 확인
2. 권한 문제: 시크릿 모드에서 테스트
3. 파일 크기: 100MB 이하 확인
```

#### 성능 문제 (느린 렌더링)
```bash
# 최적화 방법
1. 자동 렌더링 끄기: 수동 모드 사용
2. 복잡한 다이어그램: 분할하여 작성
3. 브라우저 탭: 다른 탭 닫기
```

### 디버깅 모드

#### 브라우저 개발자 도구
```bash
# Chrome
F12 또는 Ctrl+Shift+I

# 확인할 항목
1. Console 탭: JavaScript 오류
2. Network 탭: API 요청 상태
3. Storage 탭: 로컬 저장소 데이터
```

#### 로그 수집
```bash
# 방법 1: 브라우저 콘솔
console.log("Debug info")

# 방법 2: 서버 로그
tail -f backend/logs/app.log

# 방법 3: 디버그 스크립트
python scripts/debug_info.py
```

## 💡 팁과 트릭

### 효율적인 작업 방법

#### 1. 템플릿 활용
```plantuml
# 자주 사용하는 템플릿 저장
@startuml "기본 시퀀스"
participant A
participant B
A -> B: 메시지
@enduml
```

#### 2. 주석 활용
```plantuml
@startuml
' 이것은 주석입니다
/' 
여러 줄 주석도 
가능합니다
'/
Alice -> Bob: Hello
@enduml
```

#### 3. 색상 및 스타일
```plantuml
@startuml
Alice -> Bob #red: 중요한 메시지
note right: 빨간색으로 강조
@enduml
```

### 생산성 향상

#### 1. 키보드 단축키 활용
- 자주 사용하는 기능은 단축키로
- 커스텀 단축키 설정 가능

#### 2. 자동완성 활용
- Tab 키로 제안 수락
- Ctrl+Space로 강제 제안

#### 3. 파일 조직화
```bash
# 권장 폴더 구조
project/
├── sequence/     # 시퀀스 다이어그램
├── class/        # 클래스 다이어그램  
├── usecase/      # 유스케이스 다이어그램
└── activity/     # 활동 다이어그램
```

---

**이 가이드를 통해 PlantUMLMCP를 효과적으로 활용하여 멋진 다이어그램을 만들어보세요!** 🎨
