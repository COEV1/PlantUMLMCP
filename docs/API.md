# PlantUMLMCP API 문서

## 📡 API 개요

PlantUMLMCP는 RESTful API를 통해 모든 기능에 프로그래밍 방식으로 접근할 수 있습니다.

### Base URL
```
개발 환경: http://localhost:8000
프로덕션: https://your-domain.com
```

### 인증
현재 버전(v1.0.0)에서는 인증이 필요하지 않습니다. 향후 버전에서 API 키 기반 인증이 추가될 예정입니다.

### Content-Type
```
요청: application/json
응답: application/json
```

## 🏥 시스템 상태

### GET /api/health
시스템 상태를 확인합니다.

**요청**
```bash
curl -X GET "http://localhost:8000/api/health"
```

**응답**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2025-06-05T10:30:00Z",
  "uptime": 3600,
  "components": {
    "plantuml": "ok",
    "filesystem": "ok",
    "renderer": "ok"
  }
}
```

### GET /api/version
현재 API 버전 정보를 반환합니다.

**요청**
```bash
curl -X GET "http://localhost:8000/api/version"
```

**응답**
```json
{
  "api_version": "1.0.0",
  "plantuml_version": "1.2023.13",
  "python_version": "3.11.0",
  "build_date": "2025-06-05",
  "features": ["offline_mode", "real_time_rendering", "file_management"]
}
```

## 🎨 PlantUML 렌더링

### POST /api/plantuml/render
PlantUML 코드를 이미지로 렌더링합니다.

**요청**
```bash
curl -X POST "http://localhost:8000/api/plantuml/render" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "@startuml\nAlice -> Bob: Hello\n@enduml",
    "format": "SVG",
    "options": {
      "theme": "default",
      "scale": 1.0
    }
  }'
```

**요청 파라미터**
```typescript
interface RenderRequest {
  code: string;                    // PlantUML 코드 (필수)
  format: "SVG" | "PNG" | "TXT";  // 출력 형식 (기본: SVG)
  options?: {
    theme?: string;                // 테마 (기본: default)
    scale?: number;                // 크기 배율 (기본: 1.0)
    background?: string;           // 배경색 (기본: white)
    dpi?: number;                  // DPI (PNG만, 기본: 150)
  };
}
```

**응답**
```json
{
  "success": true,
  "format": "SVG",
  "data": "<svg>...</svg>",
  "metadata": {
    "width": 200,
    "height": 150,
    "render_time": 0.5,
    "diagram_type": "sequence"
  }
}
```

### POST /api/plantuml/validate
PlantUML 코드의 문법을 검증합니다.

**요청**
```bash
curl -X POST "http://localhost:8000/api/plantuml/validate" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "@startuml\nAlice -> Bob: Hello\n@enduml"
  }'
```

**응답**
```json
{
  "valid": true,
  "score": 100,
  "errors": [],
  "warnings": [],
  "suggestions": [],
  "diagram_type": "sequence",
  "line_count": 3,
  "complexity": "low"
}
```

**오류가 있는 경우**
```json
{
  "valid": false,
  "score": 65,
  "errors": [
    {
      "line": 2,
      "column": 10,
      "type": "syntax_error",
      "message": "Unexpected token '->'",
      "suggestion": "참여자를 먼저 정의해주세요"
    }
  ],
  "warnings": [
    {
      "line": 1,
      "type": "style_warning", 
      "message": "제목이 없습니다"
    }
  ]
}
```

## 📁 파일 관리

### GET /api/files/list
파일 목록을 조회합니다.

**요청**
```bash
curl -X GET "http://localhost:8000/api/files/list?directory=/"
```

**쿼리 파라미터**
```typescript
interface ListFilesQuery {
  directory?: string;    // 디렉토리 경로 (기본: /)
  filter?: string;       // 파일 확장자 필터 (예: .puml)
  sort?: "name" | "date" | "size";  // 정렬 기준
  order?: "asc" | "desc";           // 정렬 순서
  limit?: number;                   // 결과 제한 (기본: 100)
  offset?: number;                  // 페이지네이션 오프셋
}
```

**응답**
```json
{
  "files": [
    {
      "name": "diagram1.puml",
      "path": "/diagrams/diagram1.puml",
      "size": 1024,
      "created_at": "2025-06-01T10:00:00Z",
      "modified_at": "2025-06-05T15:30:00Z",
      "type": "file",
      "extension": ".puml"
    },
    {
      "name": "sequence",
      "path": "/diagrams/sequence",
      "type": "directory",
      "file_count": 5
    }
  ],
  "total": 2,
  "directory": "/diagrams"
}
```

### GET /api/files/content/{file_path}
파일 내용을 조회합니다.

**요청**
```bash
curl -X GET "http://localhost:8000/api/files/content/diagram1.puml"
```

**응답**
```json
{
  "success": true,
  "content": "@startuml\nAlice -> Bob: Hello\n@enduml",
  "metadata": {
    "name": "diagram1.puml",
    "size": 35,
    "encoding": "utf-8",
    "line_count": 3,
    "last_modified": "2025-06-05T15:30:00Z"
  }
}
```

### POST /api/files/upload
새 파일을 업로드합니다.

**요청**
```bash
curl -X POST "http://localhost:8000/api/files/upload" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "new_diagram.puml",
    "content": "@startuml\nAlice -> Bob: Hello\n@enduml",
    "directory": "/diagrams"
  }'
```

**요청 파라미터**
```typescript
interface UploadRequest {
  name: string;        // 파일명 (필수)
  content: string;     // 파일 내용 (필수)
  directory?: string;  // 저장 디렉토리 (기본: /)
  overwrite?: boolean; // 덮어쓰기 허용 (기본: false)
}
```

**응답**
```json
{
  "success": true,
  "message": "파일이 성공적으로 업로드되었습니다",
  "file": {
    "name": "new_diagram.puml",
    "path": "/diagrams/new_diagram.puml",
    "size": 35,
    "created_at": "2025-06-05T16:00:00Z"
  }
}
```

### PUT /api/files/save
기존 파일을 저장합니다.

**요청**
```bash
curl -X PUT "http://localhost:8000/api/files/save" \
  -H "Content-Type: application/json" \
  -d '{
    "path": "/diagrams/diagram1.puml",
    "content": "@startuml\nAlice -> Bob: Updated message\n@enduml"
  }'
```

**응답**
```json
{
  "success": true,
  "message": "파일이 성공적으로 저장되었습니다",
  "file": {
    "path": "/diagrams/diagram1.puml",
    "size": 45,
    "modified_at": "2025-06-05T16:05:00Z",
    "backup_created": true
  }
}
```

### DELETE /api/files/delete/{file_path}
파일을 삭제합니다.

**요청**
```bash
curl -X DELETE "http://localhost:8000/api/files/delete/diagram1.puml"
```

**응답**
```json
{
  "success": true,
  "message": "파일이 성공적으로 삭제되었습니다",
  "deleted_file": "/diagrams/diagram1.puml",
  "backup_location": "/backups/diagram1_20250605.puml"
}
```

## 📤 내보내기

### POST /api/export/diagram
다이어그램을 다양한 형식으로 내보냅니다.

**요청**
```bash
curl -X POST "http://localhost:8000/api/export/diagram" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "@startuml\nAlice -> Bob: Hello\n@enduml",
    "format": "PNG",
    "options": {
      "dpi": 300,
      "quality": "high",
      "background": "white",
      "scale": 2.0
    }
  }'
```

**요청 파라미터**
```typescript
interface ExportRequest {
  code: string;                              // PlantUML 코드
  format: "SVG" | "PNG" | "TXT" | "PDF";    // 내보내기 형식
  options?: {
    dpi?: number;                            // 해상도 (72,150,300,600)
    quality?: "low" | "medium" | "high";     // 품질
    background?: string;                     // 배경색
    scale?: number;                          // 크기 배율 (0.5-5.0)
    width?: number;                          // 너비 (픽셀)
    height?: number;                         // 높이 (픽셀)
  };
  filename?: string;                         // 파일명 (기본: 자동생성)
}
```

**응답**
```json
{
  "success": true,
  "format": "PNG",
  "filename": "diagram_20250605_160500.png",
  "size": 15360,
  "download_url": "/api/download/diagram_20250605_160500.png",
  "metadata": {
    "width": 400,
    "height": 300,
    "dpi": 300,
    "file_size": "15.0 KB"
  }
}
```

### GET /api/download/{filename}
내보낸 파일을 다운로드합니다.

**요청**
```bash
curl -X GET "http://localhost:8000/api/download/diagram_20250605_160500.png" \
  --output diagram.png
```

## 🔧 설정 관리

### GET /api/settings
현재 설정을 조회합니다.

**응답**
```json
{
  "editor": {
    "theme": "vs-dark",
    "fontSize": 14,
    "tabSize": 2,
    "wordWrap": true,
    "lineNumbers": true,
    "autoSave": true,
    "autoSaveDelay": 3000
  },
  "rendering": {
    "autoRender": true,
    "debounceDelay": 500,
    "defaultFormat": "SVG",
    "theme": "default"
  },
  "ui": {
    "theme": "dark",
    "language": "ko"
  }
}
```

### PUT /api/settings
설정을 업데이트합니다.

**요청**
```bash
curl -X PUT "http://localhost:8000/api/settings" \
  -H "Content-Type: application/json" \
  -d '{
    "editor": {
      "fontSize": 16,
      "autoSave": false
    }
  }'
```

## 📊 통계 및 모니터링

### GET /api/stats
사용 통계를 조회합니다.

**응답**
```json
{
  "session": {
    "start_time": "2025-06-05T10:00:00Z",
    "duration": 3600,
    "files_opened": 5,
    "diagrams_rendered": 23,
    "exports_created": 3
  },
  "performance": {
    "avg_render_time": 1.2,
    "total_renders": 150,
    "cache_hit_rate": 0.85,
    "memory_usage": "45.2 MB"
  },
  "popular_diagram_types": [
    {"type": "sequence", "count": 12},
    {"type": "class", "count": 8},
    {"type": "usecase", "count": 3}
  ]
}
```

## ❌ 오류 응답

### 오류 형식
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "PlantUML 코드에 문법 오류가 있습니다",
    "details": {
      "line": 2,
      "column": 10,
      "suggestion": "참여자를 먼저 정의해주세요"
    }
  },
  "timestamp": "2025-06-05T16:00:00Z",
  "request_id": "req_123456"
}
```

### HTTP 상태 코드
```bash
200 OK: 성공
400 Bad Request: 잘못된 요청
404 Not Found: 리소스 없음
422 Unprocessable Entity: 검증 오류
500 Internal Server Error: 서버 오류
503 Service Unavailable: 서비스 사용 불가
```

### 오류 코드
```typescript
enum ErrorCodes {
  VALIDATION_ERROR = "VALIDATION_ERROR",
  FILE_NOT_FOUND = "FILE_NOT_FOUND", 
  PLANTUML_ERROR = "PLANTUML_ERROR",
  PERMISSION_DENIED = "PERMISSION_DENIED",
  QUOTA_EXCEEDED = "QUOTA_EXCEEDED",
  INTERNAL_ERROR = "INTERNAL_ERROR"
}
```

## 🚀 사용 예제

### JavaScript/TypeScript
```typescript
// API 클라이언트 클래스
class PlantUMLMCPAPI {
  constructor(private baseURL: string = 'http://localhost:8000') {}

  async renderDiagram(code: string, format: string = 'SVG') {
    const response = await fetch(`${this.baseURL}/api/plantuml/render`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ code, format })
    });
    return response.json();
  }

  async validateCode(code: string) {
    const response = await fetch(`${this.baseURL}/api/plantuml/validate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ code })
    });
    return response.json();
  }
}

// 사용 예제
const api = new PlantUMLMCPAPI();
const result = await api.renderDiagram('@startuml\nAlice -> Bob\n@enduml');
console.log(result.data); // SVG 코드
```

### Python
```python
import requests
import json

class PlantUMLMCPAPI:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
    
    def render_diagram(self, code, format="SVG"):
        response = requests.post(
            f"{self.base_url}/api/plantuml/render",
            json={"code": code, "format": format}
        )
        return response.json()
    
    def validate_code(self, code):
        response = requests.post(
            f"{self.base_url}/api/plantuml/validate", 
            json={"code": code}
        )
        return response.json()

# 사용 예제
api = PlantUMLMCPAPI()
result = api.render_diagram("@startuml\nAlice -> Bob\n@enduml")
print(result["data"])  # SVG 코드
```

### curl 스크립트
```bash
#!/bin/bash
# render_diagram.sh

CODE="@startuml
Alice -> Bob: Hello Bob!
Bob -> Alice: Hello Alice!
@enduml"

curl -X POST "http://localhost:8000/api/plantuml/render" \
  -H "Content-Type: application/json" \
  -d "{\"code\": \"$CODE\", \"format\": \"SVG\"}" \
  | jq -r '.data' > diagram.svg
```

## 📝 API 변경 이력

### v1.0.0 (2025-06-05)
- 초기 API 릴리스
- 기본 렌더링 및 파일 관리 기능
- 오프라인 모드 지원

### 향후 계획 (v1.1.0)
- AI 연동 API 추가
- 인증 시스템 도입
- 실시간 협업 API
- 웹훅 지원

---

**API에 대한 문의사항이나 버그 리포트는 [GitHub Issues](https://github.com/foxywolf-hub/PlantUMLMCP/issues)를 통해 알려주세요!** 🚀
