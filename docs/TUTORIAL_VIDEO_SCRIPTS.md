# PlantUMLMCP 튜토리얼 비디오 스크립트

## 📋 목차

1. [🎬 비디오 1: 빠른 시작 (5분)](#-비디오-1-빠른-시작-5분)
2. [🎬 비디오 2: 기본 기능 마스터 (10분)](#-비디오-2-기본-기능-마스터-10분)
3. [🎬 비디오 3: 다이어그램 타입별 가이드 (15분)](#-비디오-3-다이어그램-타입별-가이드-15분)
4. [🎬 비디오 4: AI 연동 활용법 (12분)](#-비디오-4-ai-연동-활용법-12분)
5. [🎬 비디오 5: 템플릿 시스템 활용 (8분)](#-비디오-5-템플릿-시스템-활용-8분)
6. [🎬 비디오 6: 고급 팁과 요령 (10분)](#-비디오-6-고급-팁과-요령-10분)

---

## 🎬 비디오 1: 빠른 시작 (5분)

### 제목: "PlantUMLMCP로 첫 다이어그램 만들기 - 5분 완성!"

### 스크립트

#### 인트로 (30초)
**[화면: PlantUMLMCP 로고 + 제목]**

"안녕하세요! 오늘은 PlantUMLMCP를 사용해서 여러분의 첫 번째 다이어그램을 만드는 방법을 알려드리겠습니다. 

PlantUMLMCP는 AI와 함께 PlantUML 다이어그램을 쉽고 빠르게 만들 수 있는 웹 기반 도구입니다. 오프라인에서도 완벽하게 동작하며, 실시간으로 다이어그램을 확인할 수 있어요."

#### 설치 및 실행 (1분)
**[화면: 터미널 화면]**

"먼저 설치부터 시작해볼게요. 터미널을 열고 다음 명령어를 입력해주세요."

```bash
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP
python scripts/install.py
```

"설치가 완료되면 서버를 시작합니다."

```bash
python scripts/start.py
```

"브라우저에서 localhost:5187에 접속하면 PlantUMLMCP가 시작됩니다."

#### 인터페이스 소개 (1분)
**[화면: PlantUMLMCP 웹 인터페이스]**

"화면을 보시면 3개의 패널로 구성되어 있어요.
- 왼쪽: 파일 탐색기 - 프로젝트 파일들을 관리합니다
- 가운데: 코드 편집기 - PlantUML 코드를 작성합니다  
- 오른쪽: 다이어그램 뷰어 - 실시간으로 결과를 확인합니다"

#### 첫 번째 다이어그램 작성 (2분)
**[화면: 코드 편집기에 타이핑]**

"이제 첫 번째 다이어그램을 만들어봅시다. 간단한 시퀀스 다이어그램부터 시작해볼게요."

```plantuml
@startuml
title 내 첫 번째 다이어그램

Alice -> Bob: 안녕하세요!
Bob -> Alice: 반갑습니다!

note right of Bob
  PlantUMLMCP로
  쉽게 만들었어요!
end note
@enduml
```

"코드를 입력하면서 우측 패널을 보세요. 실시간으로 다이어그램이 생성되는 것을 확인할 수 있습니다!"

#### 저장 및 내보내기 (30초)
**[화면: 저장 및 내보내기 기능 시연]**

"완성된 다이어그램은 Ctrl+S로 저장하거나, 우측 패널의 내보내기 버튼으로 SVG, PNG 형식으로 다운로드할 수 있습니다."

**[내보내기 버튼 클릭 → 파일 다운로드]**

#### 마무리 (30초)
**[화면: 완성된 다이어그램]**

"축하합니다! 첫 번째 PlantUML 다이어그램을 성공적으로 만들었습니다. 

다음 비디오에서는 더 다양한 기능들을 알아보겠습니다. 구독과 좋아요 잊지 마세요!"

---

## 🎬 비디오 2: 기본 기능 마스터 (10분)

### 제목: "PlantUMLMCP 핵심 기능 완전 정복!"

### 스크립트

#### 인트로 (30초)
**[화면: PlantUMLMCP 기능 미리보기]**

"이번 비디오에서는 PlantUMLMCP의 핵심 기능들을 하나씩 살펴보겠습니다. 이 비디오를 보시면 PlantUMLMCP의 모든 기본 기능을 마스터할 수 있어요!"

#### 파일 관리 시스템 (2분)
**[화면: 파일 탐색기 패널]**

"먼저 파일 관리 기능부터 알아봅시다.

**새 파일 만들기:**
- Ctrl+N 단축키 또는 '새 파일' 버튼 클릭

**파일 업로드:**
- 드래그 앤 드롭으로 간단하게 업로드
- 또는 업로드 버튼 클릭

**파일 정보:**
- 파일 크기, 수정일 등 자동 표시
- 최근 파일 목록 제공"

**[실제 파일 업로드 시연]**

#### Monaco Editor 고급 기능 (2분 30초)
**[화면: 코드 편집기 확대]**

"PlantUMLMCP는 VS Code와 같은 Monaco Editor를 사용합니다.

**문법 하이라이팅:**
- PlantUML 전용 색상 구분
- 키워드 자동 강조

**자동완성:**
- 키워드 입력 시 자동 제안
- 탭으로 빠른 완성

**오류 검증:**
- 실시간 문법 오류 표시
- 빨간 밑줄로 오류 위치 표시

**코드 폴딩:**
- 블록 단위로 접기/펼치기
- 복잡한 다이어그램 관리에 유용"

**[각 기능 실제 시연]**

#### 실시간 렌더링 시스템 (2분)
**[화면: 코드 입력하며 실시간 렌더링 확인]**

"가장 강력한 기능 중 하나인 실시간 렌더링을 봅시다.

```plantuml
@startuml
Alice -> Bob: 메시지 1
```

코드를 입력하면서 보세요...

```plantuml
Bob -> Charlie: 메시지 2
Charlie -> Alice: 응답
```

추가할 때마다 즉시 다이어그램이 업데이트됩니다!"

#### 내보내기 및 공유 (2분)
**[화면: 내보내기 옵션들]**

"완성된 다이어그램을 다양한 형식으로 내보낼 수 있습니다.

**SVG 형식 (권장):**
- 벡터 형식으로 확대/축소 시 선명함 유지
- 웹에서 사용하기 최적

**PNG 형식:**
- 일반적인 이미지 형식
- 문서나 프레젠테이션에 삽입 용이

**TXT 형식:**
- PlantUML 소스 코드
- 다른 사람과 코드 공유 시 사용"

**[각 형식으로 내보내기 시연]**

#### 테마 및 설정 (1분 30초)
**[화면: 테마 전환 시연]**

"사용자 환경에 맞게 테마를 변경할 수 있습니다.

**다크 테마:**
- 눈의 피로 감소
- 개발자 환경에 최적

**라이트 테마:**
- 밝은 환경에서 가독성 우수
- 프레젠테이션에 적합

**자동 전환:**
- 시스템 설정에 따라 자동 변경"

#### 키보드 단축키 (1분 30초)
**[화면: 단축키 사용 시연]**

"효율적인 작업을 위한 주요 단축키들:

- **Ctrl+S**: 파일 저장
- **Ctrl+N**: 새 파일
- **Ctrl+F**: 검색
- **Ctrl+H**: 바꾸기
- **Ctrl+Z**: 실행 취소

이 단축키들만 알아도 작업 속도가 크게 향상됩니다!"

---

## 🎬 비디오 3: 다이어그램 타입별 가이드 (15분)

### 제목: "PlantUML 다이어그램 타입 완전 정복!"

### 스크립트

#### 인트로 (1분)
**[화면: 다양한 다이어그램 타입 미리보기]**

"이번 비디오에서는 PlantUML의 주요 다이어그램 타입들을 실제 예제와 함께 알아보겠습니다. 각 다이어그램을 언제, 어떻게 사용하는지 완벽하게 이해할 수 있을 거예요!"

#### 시퀀스 다이어그램 (3분)
**[화면: 시퀀스 다이어그램 작성]**

"먼저 가장 많이 사용하는 시퀀스 다이어그램입니다.

**사용 목적:** 객체 간의 시간 순서대로 상호작용을 표현

**실제 예제: 로그인 프로세스**

```plantuml
@startuml
title 사용자 로그인 프로세스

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

**고급 기능:**
- activate/deactivate로 생명선 표시
- note로 설명 추가
- group으로 논리적 그룹핑"

**[코드 입력하며 실시간 렌더링 확인]**

#### 클래스 다이어그램 (3분)
**[화면: 클래스 다이어그램 작성]**

"시스템 구조를 설계할 때 사용하는 클래스 다이어그램입니다.

**실제 예제: 전자상거래 시스템**

```plantuml
@startuml
title 전자상거래 시스템

class User {
  -id: String
  -name: String
  -email: String
  +login(): boolean
  +logout(): void
}

class Product {
  -productId: String
  -name: String
  -price: Money
  +getPrice(): Money
}

class Order {
  -orderId: String
  -orderDate: Date
  -totalAmount: Money
  +addItem(Product): void
  +calculateTotal(): Money
}

User ||--o{ Order : places
Order }o--|| Product : contains
@enduml
```

**관계 표현법:**
- 상속: --|>
- 구성: *--
- 집약: o--
- 연관: --
- 의존: ..>"

#### 유스케이스 다이어그램 (2분)
**[화면: 유스케이스 다이어그램 작성]**

"요구사항 분석에 필수인 유스케이스 다이어그램입니다.

```plantuml
@startuml
title 온라인 쇼핑몰 시스템

left to right direction

actor "고객" as Customer
actor "관리자" as Admin

rectangle "온라인 쇼핑몰" {
  Customer --> (상품 검색)
  Customer --> (장바구니 관리)
  Customer --> (주문하기)
  Customer --> (결제하기)
  
  Admin --> (상품 관리)
  Admin --> (주문 관리)
  Admin --> (고객 관리)
  
  (주문하기) .> (결제하기) : includes
  (상품 관리) .> (재고 관리) : extends
}
@enduml
```

**핵심 요소:**
- Actor: 시스템과 상호작용하는 외부 개체
- Use Case: 시스템이 제공하는 기능
- 관계: includes, extends, 일반화"

#### 액티비티 다이어그램 (2분 30초)
**[화면: 액티비티 다이어그램 작성]**

"업무 프로세스나 알고리즘 흐름을 표현하는 액티비티 다이어그램입니다.

```plantuml
@startuml
title 주문 처리 프로세스

start

:주문 접수;

if (재고 확인) then (충분)
  :결제 처리;
  if (결제 성공?) then (성공)
    :주문 확정;
    :배송 준비;
    :고객 알림;
  else (실패)
    :결제 실패 처리;
    :고객 알림;
    stop
  endif
else (부족)
  :재고 부족 알림;
  stop
endif

:배송 완료;
stop
@enduml
```

**주요 요소:**
- start/stop: 시작/종료 지점
- if/then/else: 조건 분기
- fork/join: 병렬 처리"

#### 컴포넌트 다이어그램 (2분 30초)
**[화면: 컴포넌트 다이어그램 작성]**

"시스템 아키텍처를 표현하는 컴포넌트 다이어그램입니다.

```plantuml
@startuml
title 마이크로서비스 아키텍처

package "Frontend" {
  [React App] as Frontend
  [Mobile App] as Mobile
}

package "API Gateway" {
  [Gateway Service] as Gateway
}

package "Microservices" {
  [User Service] as UserSvc
  [Order Service] as OrderSvc
  [Payment Service] as PaymentSvc
  [Notification Service] as NotificationSvc
}

package "Data Layer" {
  database "User DB" as UserDB
  database "Order DB" as OrderDB
  database "Payment DB" as PaymentDB
}

Frontend --> Gateway : HTTP/REST
Mobile --> Gateway : HTTP/REST
Gateway --> UserSvc
Gateway --> OrderSvc
Gateway --> PaymentSvc

UserSvc --> UserDB
OrderSvc --> OrderDB
PaymentSvc --> PaymentDB

OrderSvc --> NotificationSvc : Event
PaymentSvc --> NotificationSvc : Event
@enduml
```

**활용 팁:**
- package로 논리적 그룹핑
- 의존성 화살표로 관계 표현
- 인터페이스와 구현 분리"

#### 실무 활용 팁 (1분)
**[화면: 실제 프로젝트 예시]**

"각 다이어그램의 실무 활용 팁:

1. **시퀀스**: API 설계, 오류 시나리오 분석
2. **클래스**: 도메인 모델링, 데이터베이스 설계
3. **유스케이스**: 요구사항 정리, 기능 명세
4. **액티비티**: 업무 프로세스 문서화
5. **컴포넌트**: 시스템 아키텍처 설계

프로젝트 단계별로 적절한 다이어그램을 선택하는 것이 중요합니다!"

---

## 🎬 비디오 4: AI 연동 활용법 (12분)

### 제목: "AI와 함께하는 스마트 다이어그램 작성!"

### 스크립트

#### 인트로 (1분)
**[화면: AI 기능 미리보기]**

"PlantUMLMCP의 가장 혁신적인 기능인 AI 연동을 알아보겠습니다. Claude Desktop과 연동하여 자연어로 다이어그램을 생성하고, AI의 도움을 받아 더 나은 다이어그램을 만들 수 있어요!"

#### AI 설정 및 연결 (2분 30초)
**[화면: AI 설정 과정]**

"먼저 AI 기능을 설정해보겠습니다.

**Step 1: Claude Desktop 설치**
- 공식 사이트에서 Claude Desktop 다운로드
- 설치 후 실행

**Step 2: MCP 설정**
- Claude Desktop 설정 파일에 PlantUMLMCP MCP 서버 추가

```json
{
  \"mcpServers\": {
    \"plantumlmcp\": {
      \"command\": \"python\",
      \"args\": [\"/path/to/PlantUMLMCP/mcp_server/server.py\"]
    }
  }
}
```

**Step 3: PlantUMLMCP에서 AI 설정**
- 헤더의 ⚙️ AI 설정 버튼 클릭
- API 키 입력 (필요시)
- 모델 선택: Claude-3-Sonnet 권장"

**[실제 설정 과정 시연]**

#### 자연어 다이어그램 생성 (3분)
**[화면: AI 채팅 패널 사용]**

"이제 자연어로 다이어그램을 생성해봅시다.

**예제 1: 시퀀스 다이어그램**
AI에게 이렇게 요청해보세요:

*'사용자가 온라인 쇼핑몰에서 상품을 주문하는 과정을 시퀀스 다이어그램으로 만들어주세요. 사용자, 웹사이트, 결제 시스템, 재고 관리 시스템이 포함되어야 합니다.'*

**[AI 응답 및 다이어그램 생성 과정 시연]**

**예제 2: 클래스 다이어그램**
*'도서관 관리 시스템의 클래스 다이어그램을 설계해주세요. Book, Member, Librarian, Loan 클래스가 필요하고, 각각의 속성과 메서드도 포함해주세요.'*

**[AI가 생성한 다이어그램 확인]**

AI가 생성한 코드:
```plantuml
@startuml
title 도서관 관리 시스템

class Book {
  -isbn: String
  -title: String  
  -author: String
  -isAvailable: boolean
  +checkOut(): boolean
  +checkIn(): void
}

class Member {
  -memberId: String
  -name: String
  -email: String
  +borrowBook(Book): boolean
  +returnBook(Book): void
}

' ... (나머지 클래스들)
@enduml
```"

#### AI 제안 및 개선 시스템 (2분 30초)
**[화면: AI 제안 패널]**

"기존 다이어그램을 AI가 분석하고 개선사항을 제안합니다.

**AI 제안 예시:**
1. '액터의 이름을 더 구체적으로 변경하는 것이 좋겠습니다'
2. '오류 처리 시나리오를 추가하면 더 완전한 다이어그램이 됩니다'
3. '이 클래스는 단일 책임 원칙을 위반하는 것 같습니다. 분리를 고려해보세요'

**개선 프로세스:**
1. 현재 다이어그램 AI 분석
2. 개선사항 제안 확인
3. 제안 사항 적용
4. 최종 검토"

**[실제 개선 과정 시연]**

#### AI 협업 워크플로우 (2분)
**[화면: 단계별 협업 과정]**

"AI와의 효과적인 협업 방법:

**Step 1: 초안 생성**
- 자연어로 기본 요구사항 전달
- AI가 초기 다이어그램 생성

**Step 2: 검토 및 수정**
- 생성된 다이어그램 검토
- 필요시 직접 코드 수정

**Step 3: AI 피드백**
- AI 제안 패널에서 개선사항 확인
- 모범 사례 및 최적화 팁 받기

**Step 4: 반복 개선**
- AI 제안을 바탕으로 지속적 개선
- 최종 완성본 도출

이 프로세스를 통해 더 완성도 높은 다이어그램을 만들 수 있습니다!"

#### 실무 AI 활용 사례 (1분)
**[화면: 실제 프로젝트 예시]**

"실무에서의 AI 활용 사례들:

1. **신규 프로젝트 설계**
   - 요구사항을 자연어로 설명
   - AI가 아키텍처 다이어그램 초안 생성

2. **레거시 시스템 문서화**
   - 기존 코드 설명을 AI에게 전달
   - 시스템 구조 다이어그램 자동 생성

3. **코드 리뷰 지원**
   - 설계 다이어그램을 AI가 분석
   - 잠재적 문제점 및 개선사항 제안

AI는 도구일 뿐, 최종 판단은 여러분이 하셔야 합니다!"

---

## 🎬 비디오 5: 템플릿 시스템 활용 (8분)

### 제목: "템플릿으로 10배 빠른 다이어그램 작성!"

### 스크립트

#### 인트로 (30초)
**[화면: 템플릿 브라우저 미리보기]**

"반복적인 다이어그램 작성, 이제 그만! PlantUMLMCP의 강력한 템플릿 시스템으로 10배 빠르게 다이어그램을 만들어보세요!"

#### 기본 템플릿 라이브러리 (2분)
**[화면: 템플릿 브라우저 열기]**

"먼저 제공되는 기본 템플릿들을 살펴봅시다.

**템플릿 브라우저 열기:**
- 헤더의 📚 템플릿 브라우저 버튼 클릭

**20개 이상의 고품질 템플릿:**

**소프트웨어 개발 템플릿:**
- 🔄 기본 API 호출 패턴
- 🔐 OAuth 2.0 인증 흐름
- 🔄 분산 트랜잭션 사가 패턴

**비즈니스 프로세스:**
- 📋 주문 처리 워크플로우
- 👥 고객 서비스 프로세스

**시스템 아키텍처:**
- ☁️ 클라우드 배포 구조
- 🏢 온프레미스 아키텍처"

**[각 템플릿 카테고리 시연]**

#### 템플릿 검색 및 필터링 (1분 30초)
**[화면: 검색 및 필터 기능 사용]**

"원하는 템플릿을 빠르게 찾는 방법:

**검색 기능:**
- 키워드로 템플릿 제목, 설명 검색
- 예: 'API', '인증', '주문' 등

**필터링 옵션:**
- **다이어그램 타입**: 시퀀스, 클래스, 유스케이스 등
- **카테고리**: 소프트웨어, 비즈니스, 시스템 등
- **복잡도**: 초급, 중급, 고급, 전문가
- **태그**: 세부 분류 태그

**정렬 옵션:**
- 인기순, 평점순, 최신순, 이름순"

**[실제 검색 및 필터링 시연]**

#### 템플릿 미리보기 및 적용 (1분 30초)
**[화면: 템플릿 미리보기 모달]**

"템플릿을 적용하기 전에 미리 확인해봅시다.

**미리보기 기능:**
- 템플릿 카드 클릭
- PlantUML 코드와 렌더링 결과 동시 표시
- 템플릿 메타데이터 정보 (작성자, 태그, 설명)

**템플릿 적용:**
- '선택' 버튼 클릭
- 즉시 코드 에디터에 적용
- 실시간으로 다이어그램 렌더링 확인

**커스터마이징:**
- 기본 구조는 유지하면서 세부사항 수정
- 프로젝트에 맞게 이름, 속성 변경"

**[템플릿 적용 및 수정 과정 시연]**

#### 사용자 정의 템플릿 생성 (2분)
**[화면: 사용자 템플릿 생성 과정]**

"이제 나만의 템플릿을 만들어봅시다.

**템플릿 생성 과정:**

**Step 1: 다이어그램 완성**
- 재사용하고 싶은 다이어그램 작성 완료

**Step 2: 템플릿으로 저장**
- 👤 내 템플릿 버튼 클릭
- '새 템플릿 만들기' 선택

**Step 3: 메타데이터 입력**
```
제목: 내 API 문서 템플릿
설명: 팀에서 사용하는 표준 API 문서 형식
다이어그램 타입: sequence (자동 감지)
카테고리: software
복잡도: intermediate (자동 추정)
태그: api, team-standard, documentation
```

**Step 4: AI 메타데이터 자동 추출**
- AI가 코드를 분석하여 자동으로 메타데이터 제안
- 다이어그램 타입, 복잡도, 관련 태그 자동 설정"

**[실제 템플릿 생성 과정 시연]**

#### 템플릿 관리 및 활용 (30초)
**[화면: 사용자 템플릿 관리]**

"생성한 템플릿은 다양하게 관리할 수 있습니다:

**관리 기능:**
- ✏️ 편집: 기존 템플릿 수정
- 📋 복제: 템플릿 복사하여 새 버전 생성
- 🗑️ 삭제: 불필요한 템플릿 제거
- 👁️ 공개 설정: 팀과 공유 여부 결정

**활용 팁:**
- 프로젝트별 표준 템플릿 정의
- 팀 차원의 템플릿 라이브러리 구축
- 자주 사용하는 패턴을 템플릿으로 저장"

---

## 🎬 비디오 6: 고급 팁과 요령 (10분)

### 제목: "PlantUMLMCP 파워유저 되기 - 고급 팁 총정리!"

### 스크립트

#### 인트로 (30초)
**[화면: 고급 기능들 미리보기]**

"이번 비디오에서는 PlantUMLMCP를 마스터하기 위한 고급 팁과 요령들을 공유하겠습니다. 이 팁들을 알면 여러분도 PlantUML 파워유저가 될 수 있어요!"

#### 효율적인 코드 작성 기법 (2분 30초)
**[화면: 코드 작성 시연]**

"먼저 효율적인 코드 작성 기법부터 알아봅시다.

**1. 계층적 접근법:**
복잡한 다이어그램은 단계별로 작성하세요.

```plantuml
@startuml
' 1단계: 기본 구조
title 시스템 아키텍처

package Frontend
package Backend  
package Database

' 2단계: 세부 구성요소 추가
package Frontend {
  [React App]
  [Mobile App]
}

' 3단계: 관계 정의
[React App] --> [API Gateway]
@enduml
```

**2. 스타일과 테마 활용:**
```plantuml
@startuml
!theme aws-orange
skinparam backgroundColor #FFFACD
skinparam participant BackgroundColor #87CEEB

actor User #lightblue
participant System #lightgreen
@enduml
```

**3. 재사용 가능한 요소:**
```plantuml
@startuml
!define MICROSERVICE(name, tech) rectangle name as name << tech >>

MICROSERVICE(UserService, Spring Boot)
MICROSERVICE(OrderService, Node.js)
@enduml
```"

#### 디버깅 및 오류 해결 (2분)
**[화면: 일반적인 오류들과 해결 방법]**

"PlantUML 작성 시 자주 발생하는 오류들을 해결해봅시다.

**흔한 오류 1: 구문 오류**
```
오류: Syntax error near 'Alice'
원인: @startuml/@enduml 누락
해결: 항상 @startuml로 시작, @enduml로 종료
```

**흔한 오류 2: 렌더링 실패**
```
증상: 다이어그램이 표시되지 않음
원인: 특수문자나 한글 인코딩 문제
해결: UTF-8 인코딩 확인, 특수문자는 따옴표로 감싸기
```

**디버깅 팁:**
1. 코드를 단계별로 주석 처리하여 오류 위치 찾기
2. 간단한 버전부터 시작하여 점진적 확장
3. PlantUML 공식 문서 참조"

#### 성능 최적화 기법 (2분)
**[화면: 성능 최적화 예시]**

"대용량 다이어그램의 성능을 최적화하는 방법:

**1. 다이어그램 분할:**
```plantuml
' ❌ 하나의 거대한 다이어그램
@startuml
' 100줄 이상의 복잡한 다이어그램
@enduml

' ✅ 논리적 단위로 분할
@startuml overview
!include user-service.puml
!include order-service.puml  
!include payment-service.puml
@enduml
```

**2. 스타일 최적화:**
```plantuml
' ✅ 효율적인 스타일링
@startuml
skinparam monochrome true
skinparam handwritten false
@enduml
```

**3. 메모리 관리:**
- 불필요한 노트나 장식 요소 최소화
- 복잡한 색상 그라데이션 피하기
- 큰 다이어그램은 SVG 형식 사용"

#### 협업 및 프로젝트 관리 (2분)
**[화면: 팀 협업 시나리오]**

"팀에서 PlantUMLMCP를 효과적으로 사용하는 방법:

**1. 파일 명명 규칙:**
```
프로젝트-타입-기능-버전.puml
예: ecommerce-seq-login-v1.puml
    ecommerce-class-user-v2.puml
```

**2. Git 버전 관리:**
```bash
git add diagrams/
git commit -m \"Add user authentication sequence diagram\"
git push origin feature/auth-design
```

**3. 문서화 표준:**
```plantuml
@startuml
' 작성자: 홍길동
' 작성일: 2025-06-13  
' 목적: 사용자 인증 프로세스 설계
' 리뷰어: 김개발
' 버전: 1.0

title 사용자 인증 프로세스 v1.0
@enduml
```

**4. 리뷰 프로세스:**
- Pull Request에 다이어그램 포함
- 변경사항에 대한 명확한 설명
- 팀원 리뷰 후 병합"

#### 고급 PlantUML 기능 활용 (1분 30초)
**[화면: 고급 기능 시연]**

"PlantUML의 고급 기능들을 활용해봅시다:

**1. 조건부 포함:**
```plantuml
@startuml
!if %variable_defined(\"DETAILED\")
  note right: 상세 정보 표시
!endif
@enduml
```

**2. 함수와 매크로:**
```plantuml
@startuml
!function $success($msg)
  !return \"<color:green>✓</color> \" + $msg
!endfunction

Alice -> Bob: $success(\"로그인 성공\")
@enduml
```

**3. JSON 데이터 활용:**
```plantuml
@startjson
{
  \"users\": [
    {\"name\": \"Alice\", \"role\": \"admin\"},
    {\"name\": \"Bob\", \"role\": \"user\"}  
  ]
}
@endjson
```"

#### 마무리 및 다음 단계 (1분 30초)
**[화면: 학습 로드맵]**

"축하합니다! PlantUMLMCP의 모든 핵심 기능을 마스터했습니다.

**지금까지 배운 내용:**
✅ 기본 설치 및 설정
✅ 5가지 주요 다이어그램 타입
✅ AI 연동 및 자연어 생성
✅ 템플릿 시스템 활용
✅ 고급 기법 및 최적화

**다음 단계 제안:**
1. **실제 프로젝트 적용**: 현재 진행 중인 프로젝트에 적용
2. **팀 도입**: 팀원들과 함께 표준화
3. **고급 기능 탐구**: PlantUML 공식 문서 심화 학습
4. **커뮤니티 참여**: GitHub, Stack Overflow에서 경험 공유

**유용한 리소스:**
- PlantUMLMCP GitHub: 업데이트 및 이슈 리포트
- PlantUML 공식 사이트: 전체 문법 레퍼런스
- 커뮤니티 템플릿: 다른 사용자들의 템플릿 공유

여러분의 PlantUML 여정을 응원합니다! 
구독과 좋아요, 그리고 댓글로 여러분의 경험을 공유해주세요!"

---

## 📋 비디오 제작 가이드라인

### 기술적 요구사항

#### 화면 녹화 설정
- **해상도**: 1920x1080 (Full HD)
- **프레임율**: 30fps
- **비디오 코덱**: H.264
- **오디오**: 44.1kHz, 스테레오

#### 소프트웨어 권장사항
- **화면 녹화**: OBS Studio, Camtasia
- **비디오 편집**: DaVinci Resolve, Adobe Premiere
- **오디오 편집**: Audacity

### 스타일 가이드

#### 비주얼 스타일
- **브랜드 컬러**: PlantUMLMCP 테마 컬러 사용
- **폰트**: 가독성 좋은 산세리프 (Roboto, Inter)
- **커서**: 확대된 커서로 시청자 시선 유도
- **화면 전환**: 부드러운 페이드 인/아웃

#### 오디오 스타일
- **톤**: 친근하고 전문적인 어조
- **속도**: 분당 150-180 단어 (이해하기 쉬운 속도)
- **음성**: 명확한 발음, 적절한 강약 조절
- **배경음악**: 저작권 프리 음악, 낮은 볼륨

### 후편집 체크리스트

#### 필수 요소
- [ ] 인트로/아웃트로 추가
- [ ] 챕터 마커 설정
- [ ] 자막 추가 (선택사항)
- [ ] 썸네일 이미지 제작
- [ ] 비디오 설명 작성

#### 최적화
- [ ] 모바일 최적화 확인
- [ ] 로딩 시간 최소화
- [ ] SEO 키워드 포함
- [ ] 관련 비디오 링크 추가

---

**🎬 비디오 시리즈 완성!**

이 스크립트를 바탕으로 PlantUMLMCP의 모든 기능을 포괄하는 완전한 비디오 튜토리얼 시리즈를 제작할 수 있습니다.

각 비디오는 독립적으로 시청 가능하면서도, 전체적으로는 체계적인 학습 경로를 제공합니다.

---

*총 제작 시간: 약 60분*  
*대상 시청자: 초급~고급 사용자*  
*업데이트: 2025년 6월 13일*
