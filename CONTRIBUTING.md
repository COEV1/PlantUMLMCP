# 🤝 PlantUMLMCP 기여 가이드

PlantUMLMCP 프로젝트에 기여해 주셔서 감사합니다! 이 가이드는 프로젝트에 효과적으로 기여하는 방법을 설명합니다.

## 📋 목차

- [기여 방법](#-기여-방법)
- [개발 환경 설정](#-개발-환경-설정)
- [코딩 가이드라인](#-코딩-가이드라인)
- [Pull Request 가이드](#-pull-request-가이드)
- [이슈 가이드](#-이슈-가이드)
- [커뮤니티 규칙](#-커뮤니티-규칙)

## 🚀 기여 방법

### 다양한 기여 방식

1. **🐛 버그 리포트**: 문제를 발견하시면 이슈로 신고해주세요
2. **✨ 기능 제안**: 새로운 기능 아이디어를 제안해주세요
3. **📚 문서 개선**: 문서의 오타나 개선사항을 제안해주세요
4. **💻 코드 기여**: 버그 수정이나 새 기능을 직접 구현해주세요
5. **🧪 테스트**: 테스트 커버리지 향상에 도움을 주세요
6. **🎨 UI/UX**: 사용자 인터페이스 개선에 참여해주세요

### 기여하기 전에

- [GitHub Issues](https://github.com/foxywolf-hub/PlantUMLMCP/issues)를 확인하여 중복된 이슈가 없는지 확인
- [프로젝트 로드맵](README.md#-로드맵)을 확인하여 계획된 기능인지 확인
- 큰 변경사항의 경우 먼저 이슈를 생성하여 논의

## 🛠️ 개발 환경 설정

### 1. 저장소 Fork 및 Clone

```bash
# 1. GitHub에서 저장소 Fork
# 2. 로컬에 Clone
git clone https://github.com/YOUR_USERNAME/PlantUMLMCP.git
cd PlantUMLMCP

# 3. 원본 저장소를 upstream으로 추가
git remote add upstream https://github.com/foxywolf-hub/PlantUMLMCP.git
```

### 2. 개발 환경 설정

```bash
# Python 가상환경 생성
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 개발 의존성 설치
pip install -r requirements-dev.txt

# Frontend 개발 환경 설정
cd frontend
npm install
cd ..
```

### 3. 개발 서버 실행

```bash
# Backend 개발 서버 (자동 리로드)
cd backend
python main.py

# Frontend 개발 서버 (핫 리로드)
cd frontend
npm run dev
```

### 4. 테스트 실행

```bash
# Backend 테스트
python -m pytest tests/

# Frontend 테스트
cd frontend
npm run test
npm run lint

# 통합 테스트
python test_mvp_integration.py
```

## 📝 코딩 가이드라인

### Python 코드 스타일

- **PEP 8** 준수
- **Type hints** 사용 권장
- **Docstring** 작성 (Google 스타일)
- **Black** 포매터 사용

```python
def render_plantuml(code: str, output_format: str = "svg") -> str:
    """PlantUML 코드를 지정된 형식으로 렌더링합니다.
    
    Args:
        code: PlantUML 소스 코드
        output_format: 출력 형식 ("svg", "png", "txt")
        
    Returns:
        렌더링된 결과 (SVG 문자열 또는 base64 인코딩된 이미지)
        
    Raises:
        ValueError: 지원하지 않는 출력 형식인 경우
    """
    pass
```

### JavaScript/TypeScript 코드 스타일

- **ESLint** 규칙 준수
- **Prettier** 포매터 사용
- **JSDoc** 주석 작성
- **React Hooks** 패턴 사용

```javascript
/**
 * PlantUML 다이어그램을 렌더링하는 커스텀 훅
 * @param {string} code - PlantUML 소스 코드
 * @param {string} format - 출력 형식
 * @returns {Object} 렌더링 결과와 상태
 */
const usePlantUMLRenderer = (code, format = 'svg') => {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  // ...
};
```

### 커밋 메시지 규칙

**Conventional Commits** 형식을 사용합니다:

```
type(scope): description

[optional body]

[optional footer]
```

#### 타입
- `feat`: 새로운 기능
- `fix`: 버그 수정
- `docs`: 문서만 변경
- `style`: 코드 의미에 영향을 주지 않는 변경사항
- `refactor`: 버그 수정이나 기능 추가가 아닌 코드 변경
- `test`: 누락된 테스트 추가 또는 기존 테스트 수정
- `chore`: 빌드 프로세스 또는 보조 도구 및 라이브러리 변경

#### 예시
```
feat(editor): add PlantUML syntax highlighting
fix(api): resolve file upload error for large files
docs(readme): update installation instructions
```

## 📥 Pull Request 가이드

### PR 생성 전 체크리스트

- [ ] 최신 `main` 브랜치에서 작업 시작
- [ ] 기능별로 별도 브랜치 생성
- [ ] 테스트 작성 및 실행
- [ ] 코드 스타일 확인
- [ ] 문서 업데이트 (필요시)

### PR 제출 과정

1. **브랜치 생성**
```bash
git checkout main
git pull upstream main
git checkout -b feature/awesome-feature
```

2. **변경사항 커밋**
```bash
git add .
git commit -m "feat: add awesome feature"
```

3. **브랜치 푸시**
```bash
git push origin feature/awesome-feature
```

4. **PR 생성**
   - GitHub에서 Pull Request 생성
   - 템플릿에 따라 설명 작성
   - 관련 이슈 링크

### PR 템플릿

```markdown
## 📝 변경사항 설명
이 PR에서 수행한 변경사항을 간략히 설명해주세요.

## 🎯 관련 이슈
Fixes #(issue_number)

## 🧪 테스트
- [ ] 새로운 테스트 추가
- [ ] 기존 테스트 모두 통과
- [ ] 수동 테스트 완료

## 📸 스크린샷 (UI 변경사항이 있는 경우)

## ✅ 체크리스트
- [ ] 코드가 프로젝트의 스타일 가이드를 따름
- [ ] 자체 검토 완료
- [ ] 문서 업데이트 (필요시)
- [ ] 테스트 추가/업데이트
```

## 🐛 이슈 가이드

### 이슈 생성 전 확인사항

1. **중복 확인**: 기존 이슈 검색
2. **재현 가능**: 문제를 재현할 수 있는 단계 제공
3. **환경 정보**: OS, 브라우저, 버전 정보 포함
4. **로그 정보**: 관련 오류 메시지나 로그

### 좋은 이슈의 예

**버그 리포트**:
- 명확한 제목
- 재현 단계
- 예상 vs 실제 동작
- 환경 정보
- 스크린샷 (필요시)

**기능 요청**:
- 문제 상황 설명
- 제안하는 해결책
- 사용 사례
- UI 목업 (필요시)

## 👥 커뮤니티 규칙

### 행동 강령

1. **존중**: 모든 참여자를 존중하고 예의를 지킵니다
2. **포용**: 다양한 배경과 경험을 가진 사람들을 환영합니다
3. **건설적**: 건설적인 피드백과 비판을 제공합니다
4. **협력**: 함께 문제를 해결하고 지식을 공유합니다

### 의사소통

- **명확하고 간결하게**: 요점을 명확히 전달
- **한국어/영어**: 두 언어 모두 환영
- **코드 예시**: 가능한 경우 코드로 설명
- **인내심**: 초보자도 환영하며 도움을 제공

## 🎯 특별 기여 영역

### Phase 2 AI 연동 준비

현재 Phase 2 (AI 연동) 준비에 도움이 필요합니다:

- **MCP 프로토콜 구현**
- **Claude Desktop 연동**
- **자연어 처리 기능**
- **AI API 클라이언트**

### 테스트 및 품질 개선

- **E2E 테스트 확장**
- **성능 최적화**
- **접근성 개선**
- **국제화 (i18n)**

## 📞 도움이 필요하세요?

- **일반 질문**: [GitHub Discussions](https://github.com/foxywolf-hub/PlantUMLMCP/discussions)
- **버그 리포트**: [GitHub Issues](https://github.com/foxywolf-hub/PlantUMLMCP/issues)
- **직접 연락**: [프로젝트 이메일](mailto:foxywolf.hub@gmail.com)

## 🙏 감사의 말

PlantUMLMCP 프로젝트에 기여해 주시는 모든 분들께 진심으로 감사드립니다. 여러분의 기여가 더 나은 도구를 만들어갑니다!

---

**Happy Contributing! 🎉**

더 궁금한 점이 있으시면 언제든지 이슈나 디스커션을 통해 문의해주세요.
