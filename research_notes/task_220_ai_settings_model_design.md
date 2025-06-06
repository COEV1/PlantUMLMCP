# Task-220: AI 설정 데이터 모델 설계 연구노트

## 📋 작업 개요
- **Task ID**: Task-220
- **제목**: AI 설정 데이터 모델 설계
- **완료일**: 2025-06-06
- **담당자**: Claude Sonnet 4

## 🎯 목표
AI API 키, 모델 종류, 연결 설정 등을 관리하는 데이터 구조 및 저장소 설계

## 🔧 구현 내용

### 1. 핵심 데이터 모델
#### `AIProvider` (Enum)
- `ANTHROPIC`: Anthropic API
- `OPENAI`: OpenAI API  
- `CLAUDE_DESKTOP`: Claude Desktop (MCP)
- `LOCAL_MODEL`: 로컬 모델

#### `AIModel` (Enum)
- **Anthropic**: Claude 3.5 Sonnet, Claude 3 Opus, Claude 3 Haiku
- **OpenAI**: GPT-4, GPT-4 Turbo, GPT-3.5 Turbo
- **Claude Desktop**: Claude Desktop Default
- **Local**: Local Llama

#### `ConnectionMode` (Enum)
- `AUTO`: 자동 감지
- `ONLINE`: 강제 온라인
- `OFFLINE`: 강제 오프라인

### 2. 메인 데이터 모델 (`AISettingsModel`)
```python
class AISettingsModel(BaseModel):
    # 기본 설정
    provider: AIProvider = AIProvider.CLAUDE_DESKTOP
    model: AIModel = AIModel.CLAUDE_DESKTOP_DEFAULT
    api_key_encrypted: Optional[str] = None
    
    # 연결 설정
    connection_mode: ConnectionMode = ConnectionMode.AUTO
    timeout: int = 30 (5-300초)
    max_retries: int = 3 (0-10회)
    
    # MCP 설정
    mcp_server_url: str = "http://localhost:8001"
    mcp_enabled: bool = True
    
    # AI 설정
    temperature: float = 0.7 (0.0-2.0)
    max_tokens: int = 4000 (100-8000)
    
    # UI 설정
    show_ai_suggestions: bool = True
    auto_apply_suggestions: bool = False
    realtime_collaboration: bool = True
```

### 3. 보안 암호화 시스템 (`EncryptionManager`)
- **암호화 키 관리**: `~/.plantumlmcp/encryption.key`
- **Fernet 암호화**: 대칭키 암호화로 API 키 보호
- **파일 권한**: 600 (소유자만 읽기/쓰기)
- **안전한 저장**: Base64 인코딩으로 안전한 문자열 변환

### 4. 설정 저장소 (`AISettingsStorage`)
- **저장 경로**: `~/.plantumlmcp/ai_settings.json`
- **JSON 형태**: 구조화된 설정 데이터
- **암호화 통합**: API 키 자동 암호화/복호화
- **오류 처리**: 손상된 파일 시 기본값 반환

### 5. 요청/응답 모델
- **`AISettingsCreate`**: 새 설정 생성 요청
- **`AISettingsUpdate`**: 부분 설정 업데이트 요청
- **`AISettingsResponse`**: API 응답 (API 키 제외)
- **`AIConnectionStatus`**: 연결 상태 정보

### 6. 유틸리티 함수
- **`get_model_list_by_provider()`**: 제공업체별 모델 목록
- **`validate_api_key_format()`**: API 키 형식 검증
- **`get_default_settings()`**: 기본 설정 생성

## ✅ 주요 특징

### 🔒 보안성
- API 키 암호화 저장
- 파일 권한 제한 (600)
- 복호화 오류 시 안전한 처리

### 🔧 확장성
- 새로운 AI 제공업체 쉽게 추가 가능
- 모델별 세부 설정 지원
- 플러그인 방식의 모듈 설계

### 📊 검증 시스템
- Pydantic 기반 데이터 검증
- 모델-제공업체 호환성 검증
- 범위 및 형식 검증

### 🎯 사용자 친화성
- 직관적인 열거형 사용
- 기본값 제공으로 쉬운 설정
- 부분 업데이트 지원

## 🧪 테스트 결과
- **총 테스트**: 11개
- **성공률**: 100%
- **검증 항목**:
  - 기본 모델 생성 및 검증
  - 암호화/복호화 기능
  - 유틸리티 함수 동작
  - API 키 형식 검증

## 📁 파일 구조
```
backend/models/
├── __init__.py              # 패키지 초기화
├── ai_settings.py           # 메인 데이터 모델
├── ai_storage.py            # 암호화 관리자
├── ai_settings_storage.py   # 설정 저장소
└── ai_utils.py              # 유틸리티 함수
```

## 🔄 다음 단계 연계
이 데이터 모델은 다음 작업들의 기반이 됩니다:
- **Task-221**: Backend AI 설정 API 구현
- **Task-222**: AI 설정 관리 컴포넌트 구현
- **Task-223**: AI 모델 선택 및 API 키 관리

## 💡 설계 철학
1. **보안 우선**: API 키 등 민감 정보 철저한 보호
2. **사용자 경험**: 직관적이고 사용하기 쉬운 인터페이스
3. **확장성**: 새로운 AI 서비스 쉽게 추가 가능
4. **안정성**: 오류 상황에서도 안전한 동작 보장

## 🎉 성과
완전한 AI 설정 관리 시스템의 데이터 기반을 구축했습니다. 보안성, 확장성, 사용성을 모두 고려한 견고한 아키텍처로 향후 AI 기능 개발의 안정적인 토대가 될 것입니다.
