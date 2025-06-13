# PlantUMLMCP 자주 묻는 질문 (FAQ)

## 📋 목차

1. [🚀 설치 및 시작](#-설치-및-시작)
2. [💻 사용법 및 기능](#-사용법-및-기능)
3. [🤖 AI 연동](#-ai-연동)
4. [🎨 템플릿 시스템](#-템플릿-시스템)
5. [🔧 문제 해결](#-문제-해결)
6. [⚡ 성능 및 최적화](#-성능-및-최적화)
7. [🔒 보안 및 프라이버시](#-보안-및-프라이버시)
8. [🚀 고급 사용법](#-고급-사용법)

---

## 🚀 설치 및 시작

### Q1: PlantUMLMCP를 설치하려면 무엇이 필요한가요?

**A:** 기본 설치 요구사항은 다음과 같습니다:

**필수 요구사항:**
- Python 3.8 이상
- Node.js 16.0 이상
- npm 8.0 이상

**권장 요구사항:**
- Java OpenJDK 17+ (PlantUML 최적 성능용)
- Git (소스 설치 시)

**자동 설치 방법:**
```bash
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP
python3 -m venv venv
source venv/bin/activate
python scripts/install.py
```

### Q2: Java가 없어도 사용할 수 있나요?

**A:** 네, 가능합니다! PlantUMLMCP는 두 가지 모드로 동작합니다:

1. **Java 있는 경우**: 로컬 PlantUML 서버 사용 (최적 성능)
2. **Java 없는 경우**: 온라인 PlantUML 서버 사용 (인터넷 연결 필요)

하지만 최상의 성능과 오프라인 사용을 위해서는 Java 17+ 설치를 권장합니다.

### Q3: Docker로 설치할 수 있나요?

**A:** 네! Docker Compose를 사용한 간편 설치를 지원합니다:

```bash
git clone https://github.com/foxywolf-hub/PlantUMLMCP.git
cd PlantUMLMCP
docker-compose up -d
```

접속: `http://localhost:5173`

### Q4: Windows에서 설치 시 주의사항이 있나요?

**A:** Windows 설치 시 다음 사항들을 확인해주세요:

1. **PowerShell 실행 정책**: 
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

2. **Python PATH 설정**: Python이 시스템 PATH에 추가되어 있는지 확인

3. **Node.js 설치**: 공식 사이트에서 LTS 버전 설치

4. **Git Bash 사용**: 명령어 실행 시 Git Bash 권장

---

## 💻 사용법 및 기능

### Q5: 첫 번째 다이어그램을 어떻게 만드나요?

**A:** 매우 간단합니다!

1. 브라우저에서 `http://localhost:5187` 접속
2. 중앙의 코드 편집기에 다음 코드 입력:
   ```plantuml
   @startuml
   Alice -> Bob: Hello!
   Bob -> Alice: Hi there!
   @enduml
   ```
3. 우측 패널에서 다이어그램 자동 생성 확인
4. `Ctrl+S`로 저장

### Q6: 오프라인에서도 사용할 수 있나요?

**A:** 네! PlantUMLMCP의 핵심 특징 중 하나입니다:

- ✅ **완전한 오프라인 동작**: 인터넷 연결 없이도 모든 기본 기능 사용 가능
- ✅ **로컬 렌더링**: Java가 설치되어 있으면 로컬에서 다이어그램 생성
- ✅ **파일 관리**: 로컬 파일 시스템과 완전 연동
- ⚠️ **AI 기능만 제외**: AI 연동 기능은 인터넷 연결 필요

### Q7: 지원하는 다이어그램 타입은 어떤 것들이 있나요?

**A:** PlantUML의 모든 다이어그램 타입을 지원합니다:

**주요 타입:**
- 🔄 **시퀀스 다이어그램**: 객체 간 상호작용
- 📊 **클래스 다이어그램**: 시스템 구조
- 👤 **유스케이스 다이어그램**: 기능적 요구사항
- ⚡ **액티비티 다이어그램**: 프로세스 흐름
- 🏗️ **컴포넌트 다이어그램**: 시스템 아키텍처

**기타 타입:**
- 상태 다이어그램, 객체 다이어그램, 배포 다이어그램
- 타이밍 다이어그램, 네트워크 다이어그램
- 마인드맵, WBS, JSON/YAML 다이어그램

### Q8: 파일을 어떻게 내보낼 수 있나요?

**A:** 다양한 형식으로 내보내기를 지원합니다:

1. **이미지 형식**:
   - **SVG**: 벡터 형식 (확대/축소 무손실) - 권장
   - **PNG**: 래스터 형식 (일반 이미지)

2. **소스 코드**:
   - **TXT**: PlantUML 소스 코드

3. **내보내기 방법**:
   - 우측 패널의 "SVG 내보내기", "PNG 내보내기" 버튼 클릭
   - 파일명 자동 생성 또는 사용자 지정

---

## 🤖 AI 연동

### Q9: AI 기능을 사용하려면 어떻게 설정해야 하나요?

**A:** Claude Desktop과의 연동 설정 방법:

1. **Claude Desktop 설치**:
   - 공식 사이트에서 Claude Desktop 앱 다운로드

2. **MCP 설정**:
   ```json
   {
     "mcpServers": {
       "plantumlmcp": {
         "command": "python",
         "args": ["/path/to/PlantUMLMCP/mcp_server/server.py"]
       }
     }
   }
   ```

3. **PlantUMLMCP에서 AI 설정**:
   - 헤더의 ⚙️ AI 설정 버튼 클릭
   - API 키 입력 (필요시)
   - 모델 선택

### Q10: AI로 어떤 다이어그램을 만들 수 있나요?

**A:** 자연어로 거의 모든 다이어그램을 생성할 수 있습니다:

**예시 요청들:**
```
"사용자가 로그인하는 과정을 시퀀스 다이어그램으로 만들어주세요"

"전자상거래 시스템의 주요 클래스들을 클래스 다이어그램으로 설계해주세요"

"주문 처리 프로세스를 액티비티 다이어그램으로 표현해주세요"

"마이크로서비스 아키텍처를 컴포넌트 다이어그램으로 그려주세요"
```

### Q11: AI가 생성한 다이어그램을 수정할 수 있나요?

**A:** 물론입니다! AI 협업 워크플로우:

1. **AI 생성**: 자연어로 초기 다이어그램 생성
2. **수동 편집**: 코드 에디터에서 직접 수정
3. **AI 피드백**: AI 제안 패널에서 개선사항 확인
4. **반복 개선**: AI 제안을 바탕으로 계속 개선

### Q12: AI 없이도 모든 기능을 사용할 수 있나요?

**A:** 네! AI는 **선택적 기능**입니다:

**AI 없이 가능한 기능:**
- ✅ 모든 다이어그램 작성 및 편집
- ✅ 실시간 렌더링 및 미리보기
- ✅ 파일 관리 (저장, 불러오기, 내보내기)
- ✅ 템플릿 시스템 (기본 템플릿 + 사용자 템플릿)
- ✅ 테마 및 설정

**AI 전용 기능:**
- 🤖 자연어 다이어그램 생성
- 🤖 AI 기반 개선 제안
- 🤖 코드 최적화 제안

---

## 🎨 템플릿 시스템

### Q13: 기본 제공되는 템플릿이 있나요?

**A:** 네! 20개 이상의 고품질 템플릿을 제공합니다:

**카테고리별 템플릿:**
- **소프트웨어 개발**: API 호출 패턴, OAuth 인증, 마이크로서비스
- **비즈니스 프로세스**: 주문 처리, 고객 관리, 워크플로우
- **시스템 설계**: 아키텍처 패턴, 배포 구조, 네트워크 설계
- **데이터베이스**: ER 다이어그램, 스키마 설계
- **교육**: 기본 예제, 학습용 템플릿

**템플릿 접근:**
- 헤더의 📚 템플릿 브라우저 버튼 클릭
- 검색, 필터링, 미리보기 지원

### Q14: 나만의 템플릿을 만들 수 있나요?

**A:** 물론입니다! 사용자 정의 템플릿 기능:

1. **템플릿 생성**:
   - 다이어그램 작성 완료 후
   - 👤 내 템플릿 > "새 템플릿 만들기"
   - 제목, 설명, 카테고리, 태그 입력

2. **자동 메타데이터**:
   - AI가 코드 분석하여 다이어그램 타입 자동 감지
   - 복잡도 레벨 자동 설정
   - 관련 태그 자동 생성

3. **템플릿 관리**:
   - 편집, 복제, 삭제 기능
   - 공개/비공개 설정
   - 사용 통계 확인

### Q15: 템플릿을 다른 사용자와 공유할 수 있나요?

**A:** 현재는 로컬 사용자 템플릿 기능을 지원하며, 향후 업데이트에서 공유 기능이 추가될 예정입니다:

**현재 기능:**
- ✅ 개인 템플릿 생성 및 관리
- ✅ 템플릿 내보내기 (.puml 파일)
- ✅ 팀 내 파일 공유 (Git 등 활용)

**향후 계획:**
- 🔄 온라인 템플릿 마켓플레이스
- 🔄 커뮤니티 템플릿 공유
- 🔄 팀 워크스페이스 기능

---

## 🔧 문제 해결

### Q16: 다이어그램이 렌더링되지 않아요.

**A:** 다음 단계를 확인해보세요:

1. **PlantUML 문법 확인**:
   ```plantuml
   @startuml
   ' 기본 구조가 맞는지 확인
   Alice -> Bob: test
   @enduml
   ```

2. **Java 설치 확인**:
   ```bash
   java -version
   # Java 17+ 설치 권장
   ```

3. **네트워크 연결**:
   - 오프라인 모드에서는 Java 필수
   - 온라인 모드에서는 인터넷 연결 필요

4. **브라우저 콘솔 확인**:
   - F12 > Console 탭에서 오류 메시지 확인

### Q17: 파일 업로드가 안 됩니다.

**A:** 파일 업로드 문제 해결:

1. **파일 형식 확인**:
   - 지원 형식: `.puml`, `.txt`, `.pu`
   - 텍스트 파일만 지원 (바이너리 파일 불가)

2. **파일 크기 확인**:
   - 최대 크기: 100MB
   - 권장 크기: 10MB 이하

3. **브라우저 설정**:
   - 쿠키 및 로컬 스토리지 활성화
   - 팝업 차단 해제

4. **업로드 방법**:
   - 드래그 앤 드롭
   - 업로드 버튼 클릭
   - 붙여넣기 (Ctrl+V)

### Q18: 성능이 느려요.

**A:** 성능 최적화 방법:

1. **브라우저 최적화**:
   - Chrome 사용 권장 (최적 성능)
   - 하드웨어 가속 활성화
   - 다른 탭 최소화

2. **다이어그램 최적화**:
   - 복잡한 다이어그램을 여러 개로 분할
   - 불필요한 요소 제거
   - 간단한 스타일 사용

3. **시스템 리소스**:
   - RAM 8GB 이상 권장
   - 다른 애플리케이션 종료
   - 바이러스 스캔 일시 중지

### Q19: AI 기능이 작동하지 않아요.

**A:** AI 연동 문제 해결:

1. **Claude Desktop 확인**:
   - Claude Desktop 앱 실행 상태 확인
   - MCP 서버 연결 상태 확인

2. **설정 확인**:
   - AI 설정 패널에서 API 키 확인
   - 모델 선택 상태 확인
   - 네트워크 연결 확인

3. **서버 재시작**:
   ```bash
   # MCP 서버 재시작
   python mcp_server/server.py
   ```

4. **로그 확인**:
   - 브라우저 개발자 도구에서 에러 로그 확인
   - mcp_server.log 파일 확인

---

## ⚡ 성능 및 최적화

### Q20: 대용량 다이어그램을 처리할 수 있나요?

**A:** 네, 다음 기준까지 지원합니다:

**지원 범위:**
- 파일 크기: 최대 100MB
- 다이어그램 복잡도: 1000+ 요소
- 동시 파일: 50개 이상

**최적화 팁:**
1. **모듈화**: 큰 다이어그램을 여러 개로 분할
2. **!include 사용**: 공통 부분 별도 파일로 분리
3. **간단한 스타일**: 복잡한 스타일링 최소화

### Q21: 메모리 사용량을 줄일 수 있나요?

**A:** 메모리 최적화 방법:

1. **브라우저 설정**:
   - 정기적 캐시 정리
   - 사용하지 않는 탭 종료
   - 확장 프로그램 최소화

2. **애플리케이션 설정**:
   - 자동 저장 주기 조정
   - 렌더링 캐시 크기 제한
   - 최근 파일 목록 제한

3. **시스템 관리**:
   - 정기적 재시작
   - 가상 메모리 설정 최적화

### Q22: 여러 사용자가 동시에 사용할 수 있나요?

**A:** 현재는 단일 사용자 환경에 최적화되어 있지만, 다중 사용자 지원 가능:

**현재 지원:**
- 동일 서버에서 여러 브라우저 세션
- 포트별 독립 인스턴스 실행
- Docker 컨테이너 다중 실행

**향후 계획:**
- 사용자 인증 시스템
- 프로젝트별 권한 관리
- 실시간 협업 기능

---

## 🔒 보안 및 프라이버시

### Q23: 데이터는 어디에 저장되나요?

**A:** 데이터 저장 위치:

1. **로컬 파일**:
   - 사용자가 업로드한 .puml 파일
   - 로컬 파일 시스템에 저장
   - 서버를 통해 브라우저에 전달

2. **사용자 설정**:
   - 브라우저 로컬 스토리지
   - 테마, 편집기 설정 등

3. **템플릿 데이터**:
   - backend/data/templates/ 폴더
   - JSON 형식으로 로컬 저장

4. **외부 전송 없음**:
   - 사용자 데이터가 외부 서버로 전송되지 않음
   - AI 기능 사용 시에만 선택적 전송

### Q24: AI 사용 시 데이터가 외부로 전송되나요?

**A:** AI 기능 사용 시에만 제한적 전송:

**전송되는 데이터:**
- PlantUML 코드 (AI 분석용)
- 사용자 질문 (자연어 요청)

**전송되지 않는 데이터:**
- 파일명, 폴더 구조
- 개인 설정, 브라우저 정보
- 다른 파일들의 내용

**보안 조치:**
- HTTPS 암호화 통신
- 최소한의 데이터만 전송
- 사용자 선택적 기능 (끌 수 있음)

### Q25: 기업 환경에서 사용해도 안전한가요?

**A:** 네, 기업 환경에 적합합니다:

**보안 특징:**
- ✅ **완전 오프라인 모드**: AI 기능 비활성화 시 외부 통신 없음
- ✅ **로컬 데이터 저장**: 모든 데이터가 로컬에만 저장
- ✅ **오픈소스**: 코드 투명성, 보안 감사 가능
- ✅ **프라이빗 배포**: 내부 서버에 독립 설치 가능

**기업 배포 권장사항:**
1. AI 기능 비활성화 (완전 오프라인)
2. 방화벽 내부 설치
3. 정기적 보안 업데이트
4. 접근 권한 관리

---

## 🚀 고급 사용법

### Q26: 테마를 커스터마이징할 수 있나요?

**A:** 네, CSS 변수를 통한 테마 커스터마이징이 가능합니다:

```css
/* 사용자 정의 테마 */
:root {
  --primary-color: #007acc;        /* 메인 색상 */
  --secondary-color: #ff6b6b;      /* 보조 색상 */
  --background-color: #ffffff;     /* 배경 색상 */
  --text-color: #333333;           /* 텍스트 색상 */
  --border-color: #e1e4e8;         /* 테두리 색상 */
  --success-color: #28a745;        /* 성공 색상 */
  --warning-color: #ffc107;        /* 경고 색상 */
  --error-color: #dc3545;          /* 오류 색상 */
}
```

### Q27: PlantUML 고급 기능을 사용할 수 있나요?

**A:** PlantUML의 모든 고급 기능을 지원합니다:

1. **스타일링**:
   ```plantuml
   @startuml
   !theme aws-orange
   skinparam backgroundColor #FFFACD
   skinparam participant {
     BackgroundColor #87CEEB
     BorderColor #4682B4
   }
   @enduml
   ```

2. **전처리기**:
   ```plantuml
   @startuml
   !define ENTITY(name) class name << (E,#FFAAAA) >>
   !include common-styles.puml
   @enduml
   ```

3. **마크로 및 함수**:
   ```plantuml
   @startuml
   !function $success($msg)
     !return "<color:green>✓</color> " + $msg
   !endfunction
   @enduml
   ```

### Q28: 외부 도구와 연동할 수 있나요?

**A:** 다양한 연동 방법을 제공합니다:

1. **Git 연동**:
   - .puml 파일 버전 관리
   - 브랜치별 다이어그램 관리
   - 협업 워크플로우

2. **CI/CD 통합**:
   ```yaml
   # GitHub Actions 예시
   - name: Generate Diagrams
     run: |
       python scripts/batch_render.py
       cp output/*.svg docs/images/
   ```

3. **API 연동**:
   ```bash
   # REST API 사용
   curl -X POST http://localhost:8002/api/plantuml/render \
     -H "Content-Type: application/json" \
     -d '{"code": "@startuml\nAlice->Bob\n@enduml"}'
   ```

### Q29: 배치 처리가 가능한가요?

**A:** 네, 스크립트를 통한 배치 처리를 지원합니다:

```bash
# 여러 파일 일괄 렌더링
python scripts/batch_render.py --input ./diagrams --output ./images

# 모든 .puml 파일을 SVG로 변환
find . -name "*.puml" -exec python scripts/single_render.py {} \;
```

### Q30: 프로그래매틱 접근이 가능한가요?

**A:** Python API를 제공합니다:

```python
from plantumlmcp import PlantUMLRenderer

# 렌더러 초기화
renderer = PlantUMLRenderer()

# 다이어그램 렌더링
code = """
@startuml
Alice -> Bob: Hello
@enduml
"""

svg_output = renderer.render(code, format='svg')
png_output = renderer.render(code, format='png')

# 파일 저장
with open('diagram.svg', 'w') as f:
    f.write(svg_output)
```

---

## 🆘 추가 도움이 필요한 경우

### 📞 지원 채널

1. **GitHub Issues**: [버그 리포트 및 기능 요청](https://github.com/foxywolf-hub/PlantUMLMCP/issues)
2. **Discussions**: [사용법 질문 및 팁 공유](https://github.com/foxywolf-hub/PlantUMLMCP/discussions)
3. **이메일**: foxywolf.hub@gmail.com

### 📚 추가 리소스

1. **공식 문서**: [설치 가이드](./INSTALL.md), [사용자 가이드](./COMPLETE_USER_GUIDE.md)
2. **PlantUML 공식**: [https://plantuml.com](https://plantuml.com)
3. **커뮤니티 위키**: [예제 모음 및 팁](https://github.com/foxywolf-hub/PlantUMLMCP/wiki)

### 🔄 업데이트 정보

- **릴리스 노트**: [CHANGELOG.md](../CHANGELOG.md)
- **로드맵**: [프로젝트 로드맵](https://github.com/foxywolf-hub/PlantUMLMCP/projects)
- **베타 기능**: [실험적 기능 테스트](https://github.com/foxywolf-hub/PlantUMLMCP/releases)

---

**이 FAQ가 도움이 되셨나요?**

추가 질문이나 개선사항이 있으시면 언제든지 [GitHub Issues](https://github.com/foxywolf-hub/PlantUMLMCP/issues)를 통해 알려주세요!

---

*마지막 업데이트: 2025년 6월 13일*  
*버전: 1.0.0*  
*총 질문 수: 30개*
