"""
Claude Desktop 연동 가이드

PlantUMLMCP 서버를 Claude Desktop에 연결하기 위한 상세 가이드입니다.
Task-200 완료 후 실제 연동 방법을 안내합니다.
"""

# Claude Desktop 연동 단계

## 1. Claude Desktop 설정 파일 위치
- macOS: ~/Library/Application Support/Claude/claude_desktop_config.json
- Windows: %APPDATA%\Claude\claude_desktop_config.json

## 2. 설정 파일 내용 (claude_desktop_config.json)
```json
{
  "mcpServers": {
    "plantumlmcp": {
      "command": "python",
      "args": [
        "/Users/donaldkim/Project/PlantUMLMCP/run_mcp_server.py"
      ],
      "description": "PlantUML Model Communication Platform - Phase 2 AI 연동 다이어그램 생성 도구",
      "env": {
        "MCP_SERVER_NAME": "PlantUMLMCP",
        "MCP_SERVER_VERSION": "2.0.0",
        "MCP_LOG_LEVEL": "INFO",
        "MCP_AI_ENABLED": "true",
        "MCP_PROTOCOL_VERSION": "2024-11-05"
      }
    }
  }
}
```

## 3. 서버 실행 확인
```bash
cd /Users/donaldkim/Project/PlantUMLMCP
source venv/bin/activate
python run_mcp_server.py
```

## 4. Claude Desktop 재시작
설정 파일 수정 후 Claude Desktop을 완전히 종료하고 재시작하세요.

## 5. 연결 확인
Claude Desktop에서 다음과 같이 테스트할 수 있습니다:
- "PlantUMLMCP 서버에 연결되어 있나요?"
- "사용할 수 있는 도구는 무엇인가요?"
- "서버 상태를 확인해주세요."

## 6. MCP 프로토콜 기능
✅ 초기화 프로토콜 (initialize/initialized)
✅ 도구 목록 조회 (tools/list)
✅ 도구 호출 (tools/call)
✅ 리소스 접근 (resources/list, resources/read)
✅ 프롬프트 관리 (prompts/list, prompts/get)
✅ 에러 처리 (JSON-RPC 2.0 표준)

## 7. 현재 사용 가능한 도구
1. get_server_info: 서버 정보 조회
2. test_connection: MCP 연결 테스트
3. get_supported_features: 지원 기능 목록

## 8. 현재 사용 가능한 리소스
1. server://status: 실시간 서버 상태
2. server://config: 서버 설정 정보

## 9. 트러블슈팅
- 서버가 시작되지 않으면: Python 가상환경과 의존성 확인
- Claude Desktop이 연결하지 못하면: 설정 파일 경로와 문법 확인
- 권한 오류: 파일 실행 권한 확인 (chmod +x run_mcp_server.py)

## 10. Phase 2 다음 단계
Task-201에서 자연어 → PlantUML 변환 기능이 추가될 예정입니다.
