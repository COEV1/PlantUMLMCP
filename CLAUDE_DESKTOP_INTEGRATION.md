# Claude Desktop 연동 가이드 (v2.0.1 업데이트)

PlantUMLMCP 서버를 Claude Desktop에 연결하기 위한 상세 가이드입니다.
**JSON 파싱 오류가 v2.0.1에서 완전히 해결되었습니다.**

## ✅ 연동 상태 (2025-06-18 업데이트)

**최신 테스트 결과:** JSON 파싱 오류 완전 해결 ✅
- 서버 연결: ✅ 정상  
- JSON-RPC 프로토콜: ✅ 정상
- 도구 호출: ✅ 정상  
- AI 기능: ✅ 자연어 → PlantUML 변환 테스트 완료

## 🔧 해결된 주요 문제

### JSON 파싱 오류 해결 (v2.0.1)
**문제**: "Unexpected non-whitespace character after JSON at position 4"
**원인**: MCP 서버가 STDERR로 로그를 출력하여 STDIO 프로토콜 오염
**해결**: 
- 모든 로그를 파일로 리다이렉션 (`mcp_server.log`)
- STDOUT에는 JSON-RPC 메시지만 출력
- MCP_ONLY 환경변수로 백엔드/프론트엔드 서버 분리

## 1. Claude Desktop 설정 파일 위치
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

## 2. 업데이트된 설정 파일 내용 (claude_desktop_config.json)

**⚠️ 중요**: v2.0.1에서 MCP_ONLY 환경변수가 추가되었습니다.

```json
{
  "mcpServers": {
    "plantumlmcp": {
      "command": "/Users/donaldkim/Project/PlantUMLMCP/venv/bin/python",
      "args": [
        "/Users/donaldkim/Project/PlantUMLMCP/run_mcp_server.py"
      ],
      "description": "PlantUML Model Communication Platform - JSON 파싱 오류 해결됨 (v2.0.1)",
      "env": {
        "MCP_SERVER_NAME": "PlantUMLMCP",
        "MCP_SERVER_VERSION": "2.0.1",
        "MCP_LOG_LEVEL": "INFO",
        "MCP_AI_ENABLED": "true",
        "MCP_PROTOCOL_VERSION": "2024-11-05",
        "MCP_ONLY": "true"
      }
    }
  }
}
```

### 주요 변경사항 (v2.0.1)
- ✅ **MCP_ONLY**: "true" 추가 (백엔드/프론트엔드 서버 분리)
- ✅ **설명 업데이트**: JSON 파싱 오류 해결 완료 표시
- ✅ **버전 업데이트**: 2.0.1로 변경

## 3. 서버 수동 실행 확인
```bash
cd /Users/donaldkim/Project/PlantUMLMCP
source venv/bin/activate
python run_mcp_server.py
```

**정상 실행시**: STDOUT에 아무것도 출력되지 않음 (로그는 `mcp_server.log` 파일에 저장)

## 4. Claude Desktop 재시작
설정 파일 수정 후 Claude Desktop을 **완전히 종료하고 재시작**하세요.

## 5. 연결 확인 명령어
Claude Desktop에서 다음과 같이 테스트:

```
PlantUMLMCP 서버에 연결되어 있나요?
```

**성공시 응답:**
```json
{
  "status": "success",
  "message": "MCP 연결이 정상적으로 작동합니다",
  "server": "PlantUMLMCP",
  "timestamp": "2025-06-06T07:13:56.195747+00:00"
}
```

## 6. 사용 가능한 도구 확인
```
사용할 수 있는 도구 목록을 보여주세요
```

## 7. AI 기능 테스트
```
네이버 쇼핑몰에서 사용자 로그인 후 상품 선택까지의 sequence diagram을 그려보자
```

## 8. 현재 지원 기능

### 🔧 기본 MCP 도구
- `get_server_info`: 서버 정보 조회
- `test_connection`: MCP 연결 테스트  
- `get_supported_features`: 지원 기능 목록

### 🤖 AI 연동 도구 (Phase 2 완료)
- `natural_language_to_plantuml`: 자연어 → PlantUML 변환
- `analyze_plantuml_code`: PlantUML 코드 분석 및 설명
- `submit_ai_request`: AI 요청 제출
- `get_request_status`: 요청 상태 확인
- `get_ai_manager_stats`: AI 관리자 통계

### 📚 리소스
- `server://status`: 실시간 서버 상태
- `server://config`: 서버 설정 정보

## 9. 트러블슈팅

### 문제: JSON 파싱 오류 ("unexpected non-whitespace character")
**원인**: 로그 출력이 STDIO를 오염시킴  
**해결**: 로그를 파일로 리다이렉션 (✅ 해결 완료)

### 문제: "Already running asyncio in this thread"
**원인**: asyncio.run() 중복 호출  
**해결**: 서버 실행 구조 개선 (✅ 해결 완료)

### 문제: 서버가 시작되지 않음
**확인사항**:
1. Python 가상환경 활성화
2. 의존성 설치: `pip install -r requirements.txt`
3. 파일 경로 확인
4. 로그 파일 확인: `tail -f mcp_server.log`

### 문제: Claude Desktop 연결 실패
**확인사항**:
1. 설정 파일 JSON 문법 검증: `python -m json.tool config.json`
2. Python 경로 정확성
3. Claude Desktop 완전 재시작

## 10. 성능 최적화 적용사항

- **로깅 최적화**: STDOUT 오염 방지를 위한 파일 로깅
- **비동기 처리**: asyncio 충돌 해결
- **메모리 관리**: 불필요한 로그 출력 제거
- **에러 처리**: 우아한 오류 복구

## 11. 다음 단계

- ✅ **Phase 2 완료**: AI 연동 기능 모든 구현 완료
- 🔄 **Phase 3 준비**: 고급 기능 및 템플릿 시스템
- 📊 **성능 모니터링**: 실제 사용 환경에서의 안정성 확보

---

**🎉 연동 테스트 완료! 모든 AI 기능이 정상 작동합니다.**