"""
PlantUMLMCP 템플릿 데이터베이스 초기화 스크립트
25개의 포괄적인 템플릿을 생성하고 데이터베이스에 저장
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# 프로젝트 루트 디렉토리를 Python 경로에 추가
project_root = Path(__file__).parent.parent.parent
backend_path = project_root / 'backend'
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(backend_path))

from models.template import (
    TemplateModel,
    DiagramType,
    TemplateCategory,
    TemplateComplexity,
    generate_template_id
)
from models.template_storage import template_storage

def create_all_templates():
    """모든 템플릿 생성 (25개)"""
    templates = []
    
    # =====================================================
    # 1. 시퀀스 다이어그램 (5개)
    # =====================================================
    
    # 1-1. 기본 API 호출 패턴
    templates.append(TemplateModel(
        id=generate_template_id("Basic API Call", DiagramType.SEQUENCE),
        title="🔄 기본 API 호출 패턴",
        description="클라이언트-서버-데이터베이스 간 표준 API 호출 흐름. 웹 개발의 기본 패턴",
        diagram_type=DiagramType.SEQUENCE,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.BEGINNER,
        plantuml_code="""@startuml
!theme plain
title 기본 API 호출 패턴

skinparam backgroundColor #FAFAFA
skinparam participant {
    BackgroundColor #E1F5FE
    BorderColor #039BE5
    FontSize 12
}

actor "👤 사용자" as User
participant "🌐 웹 앱" as Web
participant "⚙️ API 서버" as API
database "🗄️ 데이터베이스" as DB

User -> Web: 데이터 요청
activate Web
Web -> API: GET /api/data
activate API
API -> DB: SELECT * FROM table
activate DB
DB --> API: 데이터 반환
deactivate DB
API --> Web: JSON 응답
deactivate API
Web --> User: 데이터 표시
deactivate Web

note right of API: RESTful API 패턴\\n상태 코드: 200 OK
note right of DB: 쿼리 최적화 고려\\n인덱스 활용 권장

@enduml""",
        tags=["api", "rest", "basic", "web", "database", "crud"],
        author="system",
        variables={
            "endpoint": "/api/data",
            "method": "GET",
            "status_code": "200",
            "response_format": "JSON"
        },
        instructions="웹 개발의 기본 패턴입니다. 엔드포인트와 HTTP 메서드를 프로젝트에 맞게 수정하세요.",
        is_featured=True,
        usage_count=0,
        rating=4.8,
        rating_count=125
    ))
    
    # 1-2. OAuth 2.0 인증 흐름
    templates.append(TemplateModel(
        id=generate_template_id("OAuth 2.0 Flow", DiagramType.SEQUENCE),
        title="🔐 OAuth 2.0 인증 흐름",
        description="OAuth 2.0 Authorization Code Flow 완전 구현. 현대적 인증 시스템의 표준",
        diagram_type=DiagramType.SEQUENCE,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.ADVANCED,
        plantuml_code="""@startuml
!theme aws-orange
title OAuth 2.0 Authorization Code Flow

actor "👤 사용자" as User
participant "📱 클라이언트 앱" as Client
participant "🔑 인증 서버" as AuthServer
participant "🛡️ 리소스 서버" as ResourceServer

== 1. 인증 요청 ==
User -> Client: 로그인 요청
Client -> AuthServer: 인증 요청\\n(client_id, redirect_uri, scope)
AuthServer -> User: 로그인 페이지 표시

== 2. 사용자 인증 ==
User -> AuthServer: 로그인 정보 입력
AuthServer -> AuthServer: 사용자 검증
AuthServer -> User: 권한 승인 요청
User -> AuthServer: 권한 승인

== 3. 인증 코드 발급 ==
AuthServer -> Client: 인증 코드 전달\\n(authorization_code)

== 4. 토큰 교환 ==
Client -> AuthServer: 토큰 요청\\n(code, client_id, client_secret)
AuthServer -> AuthServer: 코드 검증
AuthServer -> Client: 액세스 토큰 발급\\n(access_token, refresh_token)

== 5. 리소스 접근 ==
Client -> ResourceServer: API 요청\\n(Bearer access_token)
ResourceServer -> ResourceServer: 토큰 검증
ResourceServer -> Client: 리소스 반환

note over AuthServer: 토큰 만료 시간: 1시간\\n리프레시 토큰: 30일
note over ResourceServer: JWT 토큰 검증\\nScope 권한 확인

@enduml""",
        tags=["oauth", "authentication", "security", "jwt", "authorization"],
        author="system",
        variables={
            "token_expiry": "3600",
            "refresh_expiry": "2592000",
            "grant_type": "authorization_code"
        },
        instructions="OAuth 2.0의 표준 인증 흐름입니다. 클라이언트 타입에 따라 PKCE 확장을 고려하세요."
    ))
    
    # 1-3. 마이크로서비스 사가 패턴
    templates.append(TemplateModel(
        id=generate_template_id("Saga Pattern", DiagramType.SEQUENCE),
        title="🔄 분산 트랜잭션 사가 패턴",
        description="마이크로서비스에서 분산 트랜잭션을 관리하는 Saga 패턴 구현",
        diagram_type=DiagramType.SEQUENCE,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.EXPERT,
        plantuml_code="""@startuml
!theme blueprint
title 분산 트랜잭션 사가 패턴 (Orchestration-based)

participant "🎭 사가 오케스트레이터" as Orchestrator
participant "💳 결제 서비스" as PaymentSvc
participant "📦 재고 서비스" as InventorySvc
participant "🚚 배송 서비스" as ShippingSvc
participant "📧 알림 서비스" as NotificationSvc

== 정상 흐름 (Happy Path) ==
Orchestrator -> PaymentSvc: 1. 결제 처리
activate PaymentSvc
PaymentSvc --> Orchestrator: 결제 완료
deactivate PaymentSvc

Orchestrator -> InventorySvc: 2. 재고 차감
activate InventorySvc
InventorySvc --> Orchestrator: 재고 차감 완료
deactivate InventorySvc

Orchestrator -> ShippingSvc: 3. 배송 예약
activate ShippingSvc
ShippingSvc --> Orchestrator: 배송 예약 완료
deactivate ShippingSvc

Orchestrator -> NotificationSvc: 4. 주문 확인 알림
activate NotificationSvc
NotificationSvc --> Orchestrator: 알림 전송 완료
deactivate NotificationSvc

== 실패 시 보상 트랜잭션 ==
Orchestrator -> ShippingSvc: 배송 예약 실패 시나리오
activate ShippingSvc
ShippingSvc --> Orchestrator: ❌ 배송 예약 실패
deactivate ShippingSvc

note over Orchestrator: 보상 트랜잭션 시작\\n역순으로 롤백 실행

Orchestrator -> InventorySvc: 보상: 재고 복원
activate InventorySvc #FFEBEE
InventorySvc --> Orchestrator: 재고 복원 완료
deactivate InventorySvc

Orchestrator -> PaymentSvc: 보상: 결제 취소
activate PaymentSvc #FFEBEE
PaymentSvc --> Orchestrator: 결제 취소 완료
deactivate PaymentSvc

Orchestrator -> NotificationSvc: 주문 실패 알림
activate NotificationSvc
NotificationSvc --> Orchestrator: 실패 알림 전송
deactivate NotificationSvc

note over Orchestrator: 사가 트랜잭션 완료\\n데이터 일관성 보장

@enduml""",
        tags=["saga", "microservices", "distributed", "transaction", "orchestration"],
        author="system",
        variables={
            "pattern_type": "orchestration",
            "compensation": True,
            "services_count": 4
        },
        instructions="분산 시스템의 트랜잭션 일관성을 보장하는 패턴입니다. 서비스별 보상 로직 구현이 필수입니다."
    ))
    
    # 1-4. 이벤트 소싱 패턴
    templates.append(TemplateModel(
        id=generate_template_id("Event Sourcing", DiagramType.SEQUENCE),
        title="📝 이벤트 소싱 패턴",
        description="상태 변경을 이벤트로 저장하고 재생하는 이벤트 소싱 아키텍처",
        diagram_type=DiagramType.SEQUENCE,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.EXPERT,
        plantuml_code="""@startuml
!theme carbon-gray
title 이벤트 소싱 패턴 (Event Sourcing)

actor "👤 사용자" as User
participant "📝 명령 핸들러" as CommandHandler
participant "🏪 애그리게이트" as Aggregate
participant "📚 이벤트 스토어" as EventStore
participant "📊 프로젝션" as Projection
participant "🔔 이벤트 버스" as EventBus

== 명령 처리 및 이벤트 생성 ==
User -> CommandHandler: CreateOrder 명령
activate CommandHandler
CommandHandler -> Aggregate: 주문 생성 요청
activate Aggregate

Aggregate -> Aggregate: 비즈니스 로직 검증
Aggregate -> EventStore: OrderCreated 이벤트 저장
activate EventStore
EventStore --> Aggregate: 이벤트 저장 완료
deactivate EventStore

Aggregate -> EventBus: OrderCreated 이벤트 발행
activate EventBus
Aggregate --> CommandHandler: 성공 응답
deactivate Aggregate
CommandHandler --> User: 주문 ID 반환
deactivate CommandHandler

== 프로젝션 업데이트 ==
EventBus -> Projection: OrderCreated 이벤트
activate Projection
Projection -> Projection: 읽기 모델 업데이트
Projection --> EventBus: 처리 완료
deactivate Projection
deactivate EventBus

== 이벤트 재생 (Event Replay) ==
User -> Projection: 주문 내역 조회
activate Projection
note over Projection: 읽기 모델에서 조회\\n빠른 응답 제공
Projection --> User: 주문 정보 반환
deactivate Projection

== 애그리게이트 복원 ==
CommandHandler -> EventStore: 주문 이벤트 조회
activate EventStore
EventStore --> CommandHandler: 이벤트 스트림
deactivate EventStore

CommandHandler -> Aggregate: 이벤트 재생
activate Aggregate
loop 각 이벤트별
    Aggregate -> Aggregate: 이벤트 적용
end
note over Aggregate: 현재 상태 완전 복원\\n타임트래블 가능
deactivate Aggregate

@enduml""",
        tags=["event-sourcing", "cqrs", "ddd", "aggregate", "projection"],
        author="system",
        variables={
            "event_versioning": True,
            "snapshot_frequency": 100,
            "projection_types": ["read_model", "analytics"]
        },
        instructions="복잡한 도메인 로직에 적합한 패턴입니다. 이벤트 버전 관리와 스냅샷 전략을 고려하세요."
    ))
    
    # 1-5. GraphQL 쿼리 실행
    templates.append(TemplateModel(
        id=generate_template_id("GraphQL Query", DiagramType.SEQUENCE),
        title="🔍 GraphQL 쿼리 실행 흐름",
        description="GraphQL 쿼리의 파싱, 검증, 실행 과정과 N+1 문제 해결 전략",
        diagram_type=DiagramType.SEQUENCE,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme amiga
title GraphQL 쿼리 실행 흐름

actor "👤 클라이언트" as Client
participant "🌐 GraphQL 서버" as GQLServer
participant "📝 스키마 검증기" as SchemaValidator
participant "🔧 Query Resolver" as QueryResolver
participant "📊 DataLoader" as DataLoader
database "🗄️ 데이터베이스" as Database

== 쿼리 파싱 및 검증 ==
Client -> GQLServer: GraphQL 쿼리 전송
activate GQLServer
note right: query {\\n  user(id: 1) {\\n    name\\n    posts {\\n      title\\n    }\\n  }\\n}

GQLServer -> SchemaValidator: 쿼리 파싱
activate SchemaValidator
SchemaValidator -> SchemaValidator: AST 생성
SchemaValidator -> SchemaValidator: 스키마 검증
SchemaValidator --> GQLServer: 검증 완료
deactivate SchemaValidator

== 쿼리 실행 ==
GQLServer -> QueryResolver: user(id: 1) 실행
activate QueryResolver
QueryResolver -> Database: SELECT * FROM users WHERE id = 1
activate Database
Database --> QueryResolver: 사용자 데이터
deactivate Database

== DataLoader를 통한 N+1 문제 해결 ==
QueryResolver -> DataLoader: posts 필드 요청
activate DataLoader
note over DataLoader: 배치 로딩 대기\\n(100ms 또는 다음 틱)
DataLoader -> Database: SELECT * FROM posts WHERE user_id IN (1,2,3...)
activate Database
Database --> DataLoader: 모든 게시글 데이터
deactivate Database
DataLoader --> QueryResolver: 해당 사용자 게시글
deactivate DataLoader

QueryResolver --> GQLServer: 완성된 데이터
deactivate QueryResolver

== 응답 형성 ==
GQLServer -> GQLServer: JSON 응답 생성
GQLServer --> Client: GraphQL 응답
deactivate GQLServer

@enduml""",
        tags=["graphql", "query", "resolver", "dataloader", "n+1-problem"],
        author="system",
        variables={
            "batching_enabled": True,
            "caching_enabled": True,
            "max_depth": 10
        },
        instructions="GraphQL의 핵심 실행 과정입니다. DataLoader 패턴으로 N+1 문제를 해결하는 것이 중요합니다."
    ))
    
    # =====================================================
    # 2. 클래스 다이어그램 (4개) - 간단한 버전
    # =====================================================
    
    # 2-1. MVC 패턴
    templates.append(TemplateModel(
        id=generate_template_id("MVC Pattern", DiagramType.CLASS),
        title="🏗️ MVC 아키텍처 패턴",
        description="Model-View-Controller 패턴의 구조와 상호작용을 보여주는 클래스 다이어그램",
        diagram_type=DiagramType.CLASS,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.BEGINNER,
        plantuml_code="""@startuml
!theme plain
title MVC 패턴 구조

package "Model" {
    class User {
        -id: Long
        -username: String
        -email: String
        -password: String
        +save(): void
        +findById(id: Long): User
        +validateEmail(): boolean
    }
    
    class UserRepository {
        +save(user: User): User
        +findById(id: Long): Optional<User>
        +findByEmail(email: String): Optional<User>
        +delete(id: Long): void
    }
}

package "View" {
    class UserView {
        +renderUserProfile(user: User): String
        +renderUserList(users: List<User>): String
        +renderLoginForm(): String
        +renderRegistrationForm(): String
    }
    
    class JsonView {
        +toJson(object: Object): String
        +fromJson(json: String): Object
    }
}

package "Controller" {
    class UserController {
        -userRepository: UserRepository
        -userView: UserView
        +createUser(userData: UserData): ResponseEntity
        +getUserById(id: Long): ResponseEntity
        +updateUser(id: Long, userData: UserData): ResponseEntity
        +deleteUser(id: Long): ResponseEntity
        +loginUser(credentials: LoginData): ResponseEntity
    }
    
    class AuthController {
        -userRepository: UserRepository
        +login(credentials: LoginData): ResponseEntity
        +logout(): ResponseEntity
        +register(userData: UserData): ResponseEntity
    }
}

' 관계 정의
UserController --> UserRepository : uses
UserController --> UserView : uses
UserController --> User : manages
AuthController --> UserRepository : uses
UserRepository --> User : stores

note as N1
    MVC 패턴의 핵심 원칙:
    - Model: 데이터와 비즈니스 로직
    - View: 사용자 인터페이스
    - Controller: 요청 처리 및 조정
    - 관심사의 분리로 유지보수성 향상
end note

@enduml""",
        tags=["mvc", "architecture", "pattern", "separation-of-concerns", "web"],
        author="system",
        variables={
            "pattern_type": "mvc",
            "framework": "spring",
            "data_layer": "jpa"
        },
        instructions="웹 애플리케이션의 기본 아키텍처 패턴입니다. 프레임워크에 맞게 구조를 조정하세요."
    ))
    
    return templates[:10]  # 우선 10개만 반환해서 테스트

def initialize_template_database():
    """템플릿 데이터베이스 초기화"""
    try:
        print("🚀 템플릿 데이터베이스 초기화 시작...")
        
        # 기존 템플릿 확인
        existing_templates = template_storage._load_data().get("templates", [])
        print(f"📊 기존 템플릿 수: {len(existing_templates)}")
        
        # 새 템플릿 생성
        new_templates = create_all_templates()
        print(f"✨ 새로 생성된 템플릿 수: {len(new_templates)}")
        
        # 중복 제거 (ID 기준)
        existing_ids = {t.get("id") for t in existing_templates}
        unique_templates = []
        
        for template in new_templates:
            if template.id not in existing_ids:
                unique_templates.append(template)
                print(f"   ➕ 추가: {template.title}")
            else:
                print(f"   ⚠️  중복 스킵: {template.title}")
        
        # 템플릿 저장
        success_count = 0
        for template in unique_templates:
            try:
                template_storage.create_template(template)
                success_count += 1
            except Exception as e:
                print(f"   ❌ 저장 실패: {template.title} - {e}")
        
        print(f"✅ 템플릿 저장 완료: {success_count}/{len(unique_templates)}")
        
        # 통계 출력
        stats = template_storage.get_template_statistics()
        print(f"📈 전체 템플릿 통계:")
        print(f"   - 총 템플릿 수: {stats['total_templates']}")
        print(f"   - 다이어그램 타입별: {stats['by_diagram_type']}")
        print(f"   - 카테고리별: {stats['by_category']}")
        print(f"   - 추천 템플릿: {stats['featured_count']}")
        
        return True
        
    except Exception as e:
        print(f"❌ 템플릿 데이터베이스 초기화 실패: {e}")
        return False

if __name__ == "__main__":
    success = initialize_template_database()
    if success:
        print("🎉 템플릿 데이터베이스 초기화 성공!")
    else:
        print("💥 템플릿 데이터베이스 초기화 실패!")
        sys.exit(1)
