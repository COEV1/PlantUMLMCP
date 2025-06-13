# PlantUMLMCP 완전 사용자 가이드

## 📋 목차

1. [🚀 빠른 시작](#-빠른-시작)
2. [🎯 기본 기능](#-기본-기능)
3. [📊 다이어그램 타입별 가이드](#-다이어그램-타입별-가이드)
4. [🤖 AI 연동 기능](#-ai-연동-기능)
5. [📁 파일 관리](#-파일-관리)
6. [🎨 템플릿 시스템](#-템플릿-시스템)
7. [⚙️ 고급 설정](#️-고급-설정)
8. [🔧 문제 해결](#-문제-해결)
9. [💡 팁과 요령](#-팁과-요령)

---

## 🚀 빠른 시작

### 첫 번째 다이어그램 만들기

1. **브라우저 접속**
   - 로컬 서버: `http://localhost:5187` (또는 할당된 포트)
   - 서버 실행: `npm run dev` (frontend 디렉토리에서)

2. **기본 인터페이스 이해**
   ```
   ┌─────────────────┬──────────────────┬─────────────────┐
   │   파일 탐색기    │    코드 편집기     │   다이어그램     │
   │                │                 │    미리보기      │
   │ • 파일 목록     │ • Monaco Editor  │ • 실시간 렌더링  │
   │ • 새 파일 생성  │ • 문법 하이라이팅  │ • 확대/축소     │
   │ • 파일 업로드   │ • 자동완성       │ • 내보내기      │
   │ • 최근 파일     │ • 오류 표시      │ • 테마 전환     │
   └─────────────────┴──────────────────┴─────────────────┘
   ```

3. **첫 번째 다이어그램 작성**
   ```plantuml
   @startuml
   title 내 첫 번째 다이어그램
   
   Alice -> Bob: 안녕하세요!
   Bob -> Alice: 반갑습니다!
   
   note right of Bob: PlantUMLMCP로\n쉽게 만들었어요!
   @enduml
   ```

4. **결과 확인**
   - 우측 패널에서 다이어그램 자동 생성 확인
   - 실시간으로 코드 변경 사항 반영

---

## 🎯 기본 기능

### 인터페이스 구성 요소

#### 1. 헤더 (상단)
- **로고**: PlantUMLMCP 홈
- **파일 정보**: 현재 편집 중인 파일명 표시
- **연결 상태**: 온라인/오프라인 상태 표시
- **액션 버튼**:
  - 💾 저장 (Ctrl+S)
  - 📥 다운로드
  - 📚 템플릿 브라우저
  - 👤 내 템플릿
  - 🎯 AI 제안 패널
  - ⚙️ AI 설정
  - 🌙/☀️ 테마 전환

#### 2. 좌측 패널 - 파일 탐색기
- **파일 목록**: 현재 프로젝트의 .puml 파일들
- **새로고침**: 파일 목록 업데이트
- **파일 업로드**: 드래그 앤 드롭 또는 클릭 업로드
- **파일 정보**: 크기, 수정일 표시

#### 3. 중앙 패널 - 코드 편집기
- **Monaco Editor**: VS Code와 동일한 편집 경험
- **문법 하이라이팅**: PlantUML 전용 색상 구분
- **자동완성**: 키워드 및 구문 자동 완성
- **오류 표시**: 실시간 문법 검증 및 오류 위치 표시
- **코드 폴딩**: 블록 단위 접기/펼치기

#### 4. 우측 패널 - 다이어그램 뷰어
- **실시간 렌더링**: 코드 변경 시 즉시 업데이트
- **렌더링 상태**: 성공/진행 중/오류 표시
- **내보내기 버튼**:
  - SVG: 벡터 형식 (확대/축소 무손실)
  - PNG: 래스터 형식 (일반 이미지)
  - TXT: 텍스트 형식 (소스 코드)
- **확대/축소**: 마우스 휠 또는 버튼 조작

### 키보드 단축키

| 기능 | Windows/Linux | macOS |
|------|---------------|-------|
| 저장 | `Ctrl + S` | `⌘ + S` |
| 새 파일 | `Ctrl + N` | `⌘ + N` |
| 파일 열기 | `Ctrl + O` | `⌘ + O` |
| 검색 | `Ctrl + F` | `⌘ + F` |
| 바꾸기 | `Ctrl + H` | `⌘ + H` |
| 실행 취소 | `Ctrl + Z` | `⌘ + Z` |
| 다시 실행 | `Ctrl + Y` | `⌘ + Y` |
| 전체 선택 | `Ctrl + A` | `⌘ + A` |
| 복사 | `Ctrl + C` | `⌘ + C` |
| 붙여넣기 | `Ctrl + V` | `⌘ + V` |

---

## 📊 다이어그램 타입별 가이드

### 1. 시퀀스 다이어그램 (Sequence Diagram)

**사용 목적**: 객체 간의 시간 순서대로 상호작용 표현

**기본 구문**:
```plantuml
@startuml
title 로그인 프로세스

actor 사용자 as User
participant "웹 앱" as Web
participant "인증 서버" as Auth
database "사용자 DB" as DB

User -> Web: 로그인 요청
Web -> Auth: 인증 요청
Auth -> DB: 사용자 조회
DB --> Auth: 사용자 정보
Auth --> Web: 인증 토큰
Web --> User: 로그인 성공
@enduml
```

**고급 기능**:
- **활성화 박스**: `activate`/`deactivate`
- **노트**: `note left/right of Actor: 설명`
- **그룹핑**: `group 그룹명`, `end`
- **조건문**: `alt`, `else`, `end`

### 2. 클래스 다이어그램 (Class Diagram)

**사용 목적**: 시스템의 구조와 클래스 간의 관계 표현

**기본 구문**:
```plantuml
@startuml
class User {
  -id: String
  -name: String
  -email: String
  +login(): boolean
  +logout(): void
}

class Order {
  -orderId: String
  -amount: Money
  +calculate(): Money
}

User ||--o{ Order : places
@enduml
```

**관계 표현**:
- 상속: `--|>`
- 구성: `*--`
- 집약: `o--`
- 연관: `--`
- 의존: `..>`

### 3. 유스케이스 다이어그램 (Use Case Diagram)

**사용 목적**: 시스템의 기능적 요구사항과 액터 간의 관계

```plantuml
@startuml
left to right direction

actor "고객" as Customer
actor "관리자" as Admin

rectangle "온라인 쇼핑몰" {
  Customer --> (상품 검색)
  Customer --> (주문하기)
  Customer --> (결제하기)
  
  Admin --> (상품 관리)
  Admin --> (주문 관리)
  
  (주문하기) .> (결제하기) : includes
}
@enduml
```

### 4. 액티비티 다이어그램 (Activity Diagram)

**사용 목적**: 업무 프로세스나 알고리즘의 흐름 표현

```plantuml
@startuml
start

:사용자 입력 받기;

if (입력값 유효한가?) then (예)
  :데이터 처리;
  :결과 저장;
else (아니오)
  :오류 메시지 출력;
endif

:프로세스 완료;

stop
@enduml
```

### 5. 컴포넌트 다이어그램 (Component Diagram)

**사용 목적**: 시스템의 컴포넌트 구조와 의존성 표현

```plantuml
@startuml
package "Frontend" {
  [React App]
  [Component Library]
}

package "Backend" {
  [API Server]
  [Business Logic]
}

database "Database" {
  [User Data]
  [Order Data]
}

[React App] --> [API Server] : HTTP/REST
[API Server] --> [Business Logic]
[Business Logic] --> [User Data]
[Business Logic] --> [Order Data]
@enduml
```

---

## 🤖 AI 연동 기능

### AI 설정 및 연결

1. **Claude Desktop 설정**
   - Claude Desktop 앱 설치
   - MCP 설정 파일 구성
   - PlantUMLMCP MCP 서버 등록

2. **AI 설정 패널 접속**
   - 헤더의 ⚙️ AI 설정 버튼 클릭
   - API 키 설정
   - 모델 선택 (Claude-3-Sonnet, Claude-3-Opus 등)

### 자연어 다이어그램 생성

1. **AI 채팅 패널 사용**
   - 우측 하단의 AI 채팅 패널 활용
   - 자연어로 다이어그램 요청

   **예시 요청**:
   ```
   "사용자가 로그인하고 상품을 주문하는 과정을 시퀀스 다이어그램으로 만들어주세요"
   ```

2. **AI 제안 받기**
   - 🎯 AI 제안 패널에서 개선사항 확인
   - 현재 다이어그램에 대한 AI 피드백
   - 최적화 제안 및 모범 사례 안내

### AI 협업 워크플로우

1. **초안 작성**: 간단한 다이어그램 작성
2. **AI 분석**: AI가 다이어그램 분석 및 개선점 제안
3. **반복 개선**: AI 제안을 바탕으로 다이어그램 개선
4. **완성**: 최종 다이어그램 완성 및 저장

---

## 📁 파일 관리

### 파일 작업

#### 1. 새 파일 만들기
- **방법 1**: `Ctrl+N` (단축키)
- **방법 2**: 좌측 패널 상단 "새 파일" 버튼
- **방법 3**: 메뉴 > File > New

#### 2. 파일 열기
- **파일 목록에서 선택**: 좌측 패널에서 파일명 클릭
- **파일 업로드**: 드래그 앤 드롭 또는 업로드 버튼
- **최근 파일**: 자주 사용하는 파일 빠른 접근

#### 3. 파일 저장
- **현재 파일 저장**: `Ctrl+S`
- **다른 이름으로 저장**: 다운로드 기능 활용
- **자동 저장**: 설정에서 활성화 가능 (옵션)

#### 4. 파일 내보내기
- **다이어그램 이미지**: SVG, PNG 형식 지원
- **소스 코드**: .puml 파일로 다운로드
- **다중 형식**: 한 번에 여러 형식으로 내보내기

### 프로젝트 관리

#### 폴더 구조 권장사항
```
my-project/
├── diagrams/
│   ├── sequence/
│   │   ├── login-process.puml
│   │   └── order-process.puml
│   ├── class/
│   │   └── user-model.puml
│   └── architecture/
│       └── system-overview.puml
└── exports/
    ├── images/
    └── docs/
```

#### 파일 명명 규칙
- **시퀀스**: `seq-기능명.puml`
- **클래스**: `class-모델명.puml`  
- **유스케이스**: `uc-시스템명.puml`
- **액티비티**: `act-프로세스명.puml`

---

## 🎨 템플릿 시스템

### 기본 템플릿 사용

1. **템플릿 브라우저 열기**
   - 헤더의 📚 템플릿 브라우저 버튼 클릭
   - 20개 이상의 기본 템플릿 제공

2. **템플릿 검색 및 필터링**
   - **키워드 검색**: 템플릿 제목이나 설명으로 검색
   - **타입 필터**: 다이어그램 타입별 필터
   - **카테고리 필터**: 비즈니스, 소프트웨어, 시스템 등
   - **복잡도 필터**: 초급, 중급, 고급, 전문가

3. **템플릿 미리보기**
   - 템플릿 카드 클릭으로 미리보기
   - PlantUML 코드 및 렌더링 결과 확인
   - 관련 태그 및 메타데이터 정보

### 사용자 정의 템플릿

#### 1. 템플릿 생성
1. **현재 다이어그램을 템플릿으로 저장**
   - 👤 내 템플릿 버튼 클릭
   - "새 템플릿 만들기" 선택
   - 템플릿 정보 입력:
     - 제목
     - 설명
     - 다이어그램 타입
     - 카테고리
     - 복잡도
     - 태그

2. **템플릿 메타데이터 자동 추출**
   - AI가 PlantUML 코드 분석
   - 다이어그램 타입 자동 감지
   - 복잡도 레벨 자동 설정
   - 관련 태그 자동 생성

#### 2. 템플릿 관리
- **편집**: 기존 템플릿 수정
- **복제**: 템플릿을 복사하여 새 버전 생성
- **삭제**: 불필요한 템플릿 제거
- **공개 설정**: 다른 사용자와 공유 여부

#### 3. 템플릿 활용
- **빠른 적용**: 템플릿 선택 시 즉시 코드 에디터에 적용
- **커스터마이징**: 기본 구조를 바탕으로 개인화
- **버전 관리**: 템플릿 변경 이력 추적

---

## ⚙️ 고급 설정

### 테마 설정

#### 1. 기본 테마
- **라이트 모드**: 밝은 배경의 기본 테마
- **다크 모드**: 어두운 배경의 다크 테마
- **자동 전환**: 시스템 설정에 따라 자동 전환

#### 2. 테마 커스터마이징
```css
/* 사용자 정의 CSS 변수 */
:root {
  --primary-color: #007acc;
  --background-color: #ffffff;
  --text-color: #333333;
  --accent-color: #ff6b6b;
}
```

### 편집기 설정

#### 1. Monaco Editor 설정
- **폰트 크기**: 10px ~ 24px
- **폰트 패밀리**: Consolas, Monaco, Courier New
- **줄 번호**: 표시/숨김
- **워드 랩**: 긴 줄 자동 줄바꿈
- **들여쓰기**: 2칸/4칸 스페이스 또는 탭

#### 2. PlantUML 설정
- **렌더링 엔진**: 로컬 PlantUML 서버 vs 공식 서버
- **이미지 형식**: SVG (권장), PNG
- **테마**: PlantUML 내장 테마 선택
- **DPI 설정**: 고해상도 디스플레이 최적화

### 성능 설정

#### 1. 렌더링 최적화
- **자동 렌더링**: 코드 변경 시 즉시 렌더링
- **디바운싱**: 입력 후 일정 시간 대기 후 렌더링
- **캐싱**: 이전 렌더링 결과 캐시 활용

#### 2. 메모리 관리
- **대용량 파일**: 100MB 이상 파일 처리 옵션
- **가비지 컬렉션**: 주기적 메모리 정리
- **리소스 제한**: CPU 및 메모리 사용량 제한

---

## 🔧 문제 해결

### 일반적인 오류

#### 1. 렌더링 오류
**증상**: 다이어그램이 표시되지 않음
**원인**: PlantUML 문법 오류 또는 서버 연결 문제
**해결방법**:
```plantuml
@startuml
' 기본 구조 확인
Alice -> Bob: test
@enduml
```

#### 2. 파일 업로드 실패
**증상**: 파일이 업로드되지 않음
**원인**: 파일 크기 제한 또는 형식 문제
**해결방법**:
- 파일 크기: 100MB 미만 확인
- 파일 형식: .puml, .txt 등 텍스트 파일만 지원
- 브라우저 새로고침 후 재시도

#### 3. AI 연동 문제
**증상**: AI 기능이 작동하지 않음
**원인**: API 키 설정 또는 네트워크 연결 문제
**해결방법**:
1. AI 설정 패널에서 API 키 확인
2. 네트워크 연결 상태 확인
3. Claude Desktop 연결 상태 확인

### 성능 문제

#### 1. 느린 렌더링
**원인**: 복잡한 다이어그램 또는 시스템 리소스 부족
**해결방법**:
- 다이어그램 단순화
- 브라우저 캐시 정리
- 다른 탭/앱 종료하여 메모리 확보

#### 2. 메모리 부족
**증상**: 브라우저가 느려지거나 멈춤
**해결방법**:
- 브라우저 재시작
- 대용량 파일 분할
- 불필요한 파일 정리

### 브라우저별 이슈

#### Chrome
- **장점**: 최상의 성능 및 호환성
- **이슈**: 메모리 사용량 높음
- **권장 설정**: 하드웨어 가속 활성화

#### Firefox
- **장점**: 메모리 효율성
- **이슈**: 일부 고급 기능 제한
- **권장 설정**: about:config에서 dom.storage.enabled 확인

#### Safari
- **장점**: macOS 최적화
- **이슈**: WebGL 지원 제한
- **권장 설정**: 개발자 메뉴 활성화

---

## 💡 팁과 요령

### 효율적인 다이어그램 작성

#### 1. 계층적 접근법
```plantuml
@startuml
title 시스템 아키텍처 (고수준)

package "Frontend" {
  [Web App]
}

package "Backend" {
  [API Gateway]
  [Business Logic]
}

package "Data" {
  [Database]
}

[Web App] --> [API Gateway]
[API Gateway] --> [Business Logic]
[Business Logic] --> [Database]
@enduml
```

#### 2. 색상과 스타일 활용
```plantuml
@startuml
skinparam backgroundColor #FFFACD
skinparam participant {
  BackgroundColor #87CEEB
  BorderColor #4682B4
}

participant "사용자" as User #lightblue
participant "시스템" as System #lightgreen

User -> System: 요청
System --> User: 응답
@enduml
```

#### 3. 노트와 주석 활용
```plantuml
@startuml
Alice -> Bob: 메시지

note right of Bob
  이 부분은 중요한 
  비즈니스 로직입니다.
end note

note left of Alice: 사용자 입력 검증

' 이 줄은 주석입니다 (다이어그램에 표시되지 않음)
@enduml
```

### 생산성 향상 팁

#### 1. 단축키 활용
- `Ctrl+/`: 주석 토글
- `Ctrl+D`: 현재 줄 복제
- `Alt+Up/Down`: 줄 이동
- `Ctrl+Shift+K`: 줄 삭제

#### 2. 코드 스니펫 활용
```plantuml
' 시퀀스 다이어그램 기본 템플릿
@startuml
title 제목

actor A
participant B
database C

A -> B: 요청
B -> C: 조회
C --> B: 결과
B --> A: 응답
@enduml
```

#### 3. 템플릿 재사용
- 자주 사용하는 패턴을 템플릿으로 저장
- 프로젝트별 표준 템플릿 정의
- 팀 차원의 템플릿 라이브러리 구축

### 협업 Best Practice

#### 1. 파일 명명 규칙
```
프로젝트명-다이어그램타입-기능명-버전.puml
예: ecommerce-seq-login-v1.puml
```

#### 2. 주석 활용
```plantuml
@startuml
' 작성자: 홍길동
' 작성일: 2025-06-13
' 목적: 로그인 프로세스 설계
' 버전: 1.0

title 로그인 프로세스
...
@enduml
```

#### 3. 버전 관리
- Git을 활용한 소스 코드 관리
- 의미 있는 커밋 메시지 작성
- 브랜치별 다이어그램 버전 관리

---

## 📞 추가 도움말

### 공식 문서
- **PlantUML 공식 가이드**: [https://plantuml.com](https://plantuml.com)
- **Monaco Editor 문서**: [Microsoft Monaco Editor](https://microsoft.github.io/monaco-editor/)

### 커뮤니티 리소스
- **GitHub Issues**: 버그 리포트 및 기능 요청
- **Discussions**: 사용법 질문 및 팁 공유
- **Wiki**: 고급 사용법 및 예제 모음

### 업데이트 정보
- **Release Notes**: 새로운 기능 및 버그 수정
- **Roadmap**: 향후 개발 계획
- **Beta Features**: 실험적 기능 테스트 참여

---

**이 가이드가 도움이 되셨나요?** 
더 자세한 내용이나 추가 질문이 있으시면 [GitHub Issues](https://github.com/foxywolf-hub/PlantUMLMCP/issues)를 통해 문의해주세요!

---

*마지막 업데이트: 2025년 6월 13일*
*버전: 1.0.0*
