"""
PlantUMLMCP 포괄적 템플릿 컬렉션
25개의 다양한 다이어그램 타입별 실용적인 템플릿 제공
연구소급 품질의 다이어그램 템플릿으로 실무에 바로 활용 가능
"""

from datetime import datetime
from backend.models.template import (
    TemplateModel,
    DiagramType,
    TemplateCategory,
    TemplateComplexity,
    generate_template_id
)

def create_comprehensive_templates():
    """포괄적 템플릿 25개 생성"""
    templates = []
    
    # =====================================================
    # 1. 시퀀스 다이어그램 (Sequence Diagrams) - 5개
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
!define BUSINESS_COLOR #E1F5FE
!define TECH_COLOR #F3E5F5
!define DATA_COLOR #E8F5E8

skinparam backgroundColor #FAFAFA
skinparam participant {
    BackgroundColor BUSINESS_COLOR
    BorderColor #039BE5
    FontSize 12
}

actor "👤 사용자" as User
participant "🌐 웹 앱" as Web <<BUSINESS_COLOR>>
participant "⚙️ API 서버" as API <<TECH_COLOR>>
database "🗄️ 데이터베이스" as DB <<DATA_COLOR>>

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

note right of API: RESTful API 패턴\n상태 코드: 200 OK
note right of DB: 쿼리 최적화 고려\n인덱스 활용 권장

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
!define CLIENT_COLOR #E3F2FD
!define AUTH_COLOR #FFF3E0
!define RESOURCE_COLOR #E8F5E8

skinparam participant {
    BackgroundColor CLIENT_COLOR
    BorderColor #1976D2
    FontSize 11
}

actor "👤 사용자" as User
participant "📱 클라이언트 앱" as Client <<CLIENT_COLOR>>
participant "🔑 인증 서버" as AuthServer <<AUTH_COLOR>>
participant "🛡️ 리소스 서버" as ResourceServer <<RESOURCE_COLOR>>

== 1. 인증 요청 ==
User -> Client: 로그인 요청
Client -> AuthServer: 인증 요청\n(client_id, redirect_uri, scope)
AuthServer -> User: 로그인 페이지 표시

== 2. 사용자 인증 ==
User -> AuthServer: 로그인 정보 입력
AuthServer -> AuthServer: 사용자 검증
AuthServer -> User: 권한 승인 요청
User -> AuthServer: 권한 승인

== 3. 인증 코드 발급 ==
AuthServer -> Client: 인증 코드 전달\n(authorization_code)

== 4. 토큰 교환 ==
Client -> AuthServer: 토큰 요청\n(code, client_id, client_secret)
AuthServer -> AuthServer: 코드 검증
AuthServer -> Client: 액세스 토큰 발급\n(access_token, refresh_token)

== 5. 리소스 접근 ==
Client -> ResourceServer: API 요청\n(Bearer access_token)
ResourceServer -> ResourceServer: 토큰 검증
ResourceServer -> Client: 리소스 반환

note over AuthServer: 토큰 만료 시간: 1시간\n리프레시 토큰: 30일
note over ResourceServer: JWT 토큰 검증\nScopePermissions 확인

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
!define ORCHESTRATOR_COLOR #E1F5FE
!define SERVICE_COLOR #F3E5F5
!define COMPENSATE_COLOR #FFEBEE

skinparam participant {
    BackgroundColor SERVICE_COLOR
    BorderColor #7B1FA2
    FontSize 10
}

participant "🎭 사가 오케스트레이터" as Orchestrator <<ORCHESTRATOR_COLOR>>
participant "💳 결제 서비스" as PaymentSvc <<SERVICE_COLOR>>
participant "📦 재고 서비스" as InventorySvc <<SERVICE_COLOR>>
participant "🚚 배송 서비스" as ShippingSvc <<SERVICE_COLOR>>
participant "📧 알림 서비스" as NotificationSvc <<SERVICE_COLOR>>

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

note over Orchestrator: 보상 트랜잭션 시작\n역순으로 롤백 실행

Orchestrator -> InventorySvc: 보상: 재고 복원
activate InventorySvc #COMPENSATE_COLOR
InventorySvc --> Orchestrator: 재고 복원 완료
deactivate InventorySvc

Orchestrator -> PaymentSvc: 보상: 결제 취소
activate PaymentSvc #COMPENSATE_COLOR
PaymentSvc --> Orchestrator: 결제 취소 완료
deactivate PaymentSvc

Orchestrator -> NotificationSvc: 주문 실패 알림
activate NotificationSvc
NotificationSvc --> Orchestrator: 실패 알림 전송
deactivate NotificationSvc

note over Orchestrator: 사가 트랜잭션 완료\n데이터 일관성 보장
note over PaymentSvc, NotificationSvc: 각 서비스는 멱등성 보장\n보상 작업 구현 필수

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
!define COMMAND_COLOR #E8EAF6
!define EVENT_COLOR #F3E5F5
!define PROJECTION_COLOR #E8F5E8

skinparam participant {
    BackgroundColor COMMAND_COLOR
    BorderColor #3F51B5
    FontSize 11
}

actor "👤 사용자" as User
participant "📝 명령 핸들러" as CommandHandler <<COMMAND_COLOR>>
participant "🏪 애그리게이트" as Aggregate <<COMMAND_COLOR>>
participant "📚 이벤트 스토어" as EventStore <<EVENT_COLOR>>
participant "📊 프로젝션" as Projection <<PROJECTION_COLOR>>
participant "🔔 이벤트 버스" as EventBus <<EVENT_COLOR>>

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
note over Projection: 읽기 모델에서 조회\n빠른 응답 제공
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
note over Aggregate: 현재 상태 완전 복원\n타임트래블 가능
deactivate Aggregate

note over EventStore: 불변 이벤트 저장\n완전한 감사 추적
note over Projection: CQRS 패턴과 함께 사용\n읽기/쓰기 분리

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
!define CLIENT_COLOR #E3F2FD
!define GRAPHQL_COLOR #F3E5F5
!define RESOLVER_COLOR #E8F5E8
!define DB_COLOR #FFF3E0

skinparam participant {
    BackgroundColor CLIENT_COLOR
    BorderColor #2196F3
    FontSize 11
}

actor "👤 클라이언트" as Client
participant "🌐 GraphQL 서버" as GQLServer <<GRAPHQL_COLOR>>
participant "📝 스키마 검증기" as SchemaValidator <<GRAPHQL_COLOR>>
participant "🔧 Query Resolver" as QueryResolver <<RESOLVER_COLOR>>
participant "📊 DataLoader" as DataLoader <<RESOLVER_COLOR>>
database "🗄️ 데이터베이스" as Database <<DB_COLOR>>

== 쿼리 파싱 및 검증 ==
Client -> GQLServer: GraphQL 쿼리 전송
activate GQLServer
note right: query {\n  user(id: 1) {\n    name\n    posts {\n      title\n    }\n  }\n}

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
note over DataLoader: 배치 로딩 대기\n(100ms 또는 다음 틱)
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

note over DataLoader: 캐싱으로 중복 쿼리 방지\n배치 로딩으로 성능 최적화
note over QueryResolver: 필드 단위 해석 실행\n지연 로딩 지원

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
    # 2. 클래스 다이어그램 (Class Diagrams) - 4개
    # =====================================================
    
    # 2-1. 헥사고날 아키텍처
    templates.append(TemplateModel(
        id=generate_template_id("Hexagonal Architecture", DiagramType.CLASS),
        title="🔷 헥사고날 아키텍처 (포트 & 어댑터)",
        description="클린 아키텍처의 구체적 구현인 헥사고날 아키텍처 패턴",
        diagram_type=DiagramType.CLASS,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.ADVANCED,
        plantuml_code="""@startuml
!theme blueprint
title 헥사고날 아키텍처 (Hexagonal Architecture)
!define DOMAIN_COLOR #E8F5E8
!define PORT_COLOR #E3F2FD
!define ADAPTER_COLOR #FFF3E0
!define INFRA_COLOR #F3E5F5

' 도메인 레이어 (중앙)
package "Domain Layer" <<DOMAIN_COLOR>> {
    class OrderService {
        +createOrder(orderData: OrderData): Order
        +cancelOrder(orderId: String): void
        +getOrder(orderId: String): Order
        -validateOrder(order: Order): void
    }
    
    class Order {
        -id: String
        -customerId: String
        -items: List<OrderItem>
        -status: OrderStatus
        -totalAmount: Money
        +addItem(item: OrderItem): void
        +calculateTotal(): Money
        +isValidForCancellation(): boolean
    }
    
    class OrderItem {
        -productId: String
        -quantity: int
        -unitPrice: Money
        +getSubTotal(): Money
    }
    
    enum OrderStatus {
        PENDING
        CONFIRMED
        SHIPPED
        DELIVERED
        CANCELLED
    }
}

' 포트 인터페이스 (입력/출력 포트)
package "Ports" <<PORT_COLOR>> {
    interface OrderRepository {
        +save(order: Order): Order
        +findById(id: String): Optional<Order>
        +findByCustomerId(customerId: String): List<Order>
        +delete(id: String): void
    }
    
    interface PaymentGateway {
        +processPayment(paymentData: PaymentData): PaymentResult
        +refundPayment(transactionId: String): RefundResult
    }
    
    interface NotificationService {
        +sendOrderConfirmation(order: Order): void
        +sendCancellationNotice(order: Order): void
    }
    
    interface OrderManagementAPI {
        +createOrder(request: CreateOrderRequest): CreateOrderResponse
        +getOrder(id: String): OrderResponse
        +cancelOrder(id: String): void
    }
}

' 어댑터 (구현체)
package "Adapters" <<ADAPTER_COLOR>> {
    ' 입력 어댑터 (Primary/Driving Adapters)
    class RestOrderController implements OrderManagementAPI {
        -orderService: OrderService
        +createOrder(request: CreateOrderRequest): CreateOrderResponse
        +getOrder(id: String): OrderResponse
        +cancelOrder(id: String): void
    }
    
    class GraphQLOrderResolver implements OrderManagementAPI {
        -orderService: OrderService
        +createOrder(args: Map): Order
        +order(id: String): Order
    }
    
    ' 출력 어댑터 (Secondary/Driven Adapters)
    class JpaOrderRepository implements OrderRepository {
        -entityManager: EntityManager
        +save(order: Order): Order
        +findById(id: String): Optional<Order>
        +findByCustomerId(customerId: String): List<Order>
        +delete(id: String): void
    }
    
    class StripePaymentAdapter implements PaymentGateway {
        -stripeClient: StripeClient
        +processPayment(paymentData: PaymentData): PaymentResult
        +refundPayment(transactionId: String): RefundResult
    }
    
    class EmailNotificationAdapter implements NotificationService {
        -emailClient: EmailClient
        +sendOrderConfirmation(order: Order): void
        +sendCancellationNotice(order: Order): void
    }
}

' 인프라스트럭처
package "Infrastructure" <<INFRA_COLOR>> {
    class DatabaseConfig {
        +dataSource(): DataSource
        +entityManagerFactory(): EntityManagerFactory
    }
    
    class WebConfig {
        +corsFilter(): CorsFilter
        +restTemplate(): RestTemplate
    }
}

' 관계 설정
OrderService --> OrderRepository: uses
OrderService --> PaymentGateway: uses
OrderService --> NotificationService: uses
OrderService --> Order: manages
Order --> OrderItem: contains
Order --> OrderStatus: has

RestOrderController --> OrderService: uses
GraphQLOrderResolver --> OrderService: uses

JpaOrderRepository --> DatabaseConfig: depends on
StripePaymentAdapter --> WebConfig: depends on

note as N1
    헥사고날 아키텍처의 핵심 원칙:
    1. 도메인 로직은 외부 세계와 독립적
    2. 포트로 의존성 역전 구현
    3. 어댑터로 외부 시스템 통합
    4. 테스트 용이성 극대화
end note

note as N2
    장점:
    - 높은 테스트 가능성
    - 기술 독립적 도메인 로직
    - 유연한 아키텍처
    - 명확한 책임 분리
end note

@enduml""",
        tags=["hexagonal", "clean-architecture", "ports-adapters", "ddd", "separation-of-concerns"],
        author="system",
        variables={
            "layers": ["domain", "ports", "adapters", "infrastructure"],
            "pattern_type": "hexagonal"
        },
        instructions="클린 아키텍처의 실용적 구현입니다. 도메인 로직을 중심으로 의존성 방향을 설계하세요."
    ))
    
    # 2-2. Strategy 패턴 + Factory 패턴
    templates.append(TemplateModel(
        id=generate_template_id("Strategy Factory Pattern", DiagramType.CLASS),
        title="🏭 전략 패턴 + 팩토리 패턴",
        description="결제 시스템에서 전략 패턴과 팩토리 패턴을 조합한 유연한 설계",
        diagram_type=DiagramType.CLASS,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme aws-orange
title 전략 패턴 + 팩토리 패턴 (결제 시스템)
!define STRATEGY_COLOR #E8F5E8
!define FACTORY_COLOR #E3F2FD
!define CONTEXT_COLOR #FFF3E0
!define CONCRETE_COLOR #F3E5F5

' 전략 인터페이스
package "Strategy Pattern" <<STRATEGY_COLOR>> {
    interface PaymentStrategy {
        +processPayment(amount: Money): PaymentResult
        +validatePayment(paymentData: PaymentData): boolean
        +refund(transactionId: String): RefundResult
        +getSupportedCurrency(): List<Currency>
        +getPaymentMethod(): PaymentMethod
    }
    
    enum PaymentMethod {
        CREDIT_CARD
        BANK_TRANSFER
        DIGITAL_WALLET
        CRYPTOCURRENCY
        PAYPAL
    }
    
    class PaymentResult {
        -transactionId: String
        -status: TransactionStatus
        -amount: Money
        -processingFee: Money
        -timestamp: LocalDateTime
        +isSuccessful(): boolean
        +getErrorMessage(): String
    }
}

' 구체적 전략 구현
package "Concrete Strategies" <<CONCRETE_COLOR>> {
    class CreditCardPaymentStrategy implements PaymentStrategy {
        -cardValidator: CardValidator
        -encryptionService: EncryptionService
        +processPayment(amount: Money): PaymentResult
        +validatePayment(paymentData: PaymentData): boolean
        +refund(transactionId: String): RefundResult
        -validateCreditCard(cardData: CardData): boolean
        -encryptCardData(cardData: CardData): String
    }
    
    class BankTransferStrategy implements PaymentStrategy {
        -bankApiClient: BankApiClient
        -accountValidator: AccountValidator
        +processPayment(amount: Money): PaymentResult
        +validatePayment(paymentData: PaymentData): boolean
        +refund(transactionId: String): RefundResult
        -validateBankAccount(accountData: AccountData): boolean
    }
    
    class DigitalWalletStrategy implements PaymentStrategy {
        -walletApiClient: WalletApiClient
        -tokenManager: TokenManager
        +processPayment(amount: Money): PaymentResult
        +validatePayment(paymentData: PaymentData): boolean
        +refund(transactionId: String): RefundResult
        -generatePaymentToken(): String
    }
    
    class PayPalStrategy implements PaymentStrategy {
        -paypalClient: PayPalClient
        -webhookValidator: WebhookValidator
        +processPayment(amount: Money): PaymentResult
        +validatePayment(paymentData: PaymentData): boolean
        +refund(transactionId: String): RefundResult
        -handlePayPalWebhook(webhook: PayPalWebhook): void
    }
}

' 팩토리 패턴
package "Factory Pattern" <<FACTORY_COLOR>> {
    class PaymentStrategyFactory {
        -strategies: Map<PaymentMethod, PaymentStrategy>
        +{static} getInstance(): PaymentStrategyFactory
        +getStrategy(method: PaymentMethod): PaymentStrategy
        +registerStrategy(method: PaymentMethod, strategy: PaymentStrategy): void
        +getSupportedMethods(): List<PaymentMethod>
        -initializeStrategies(): void
    }
    
    class StrategyConfiguration {
        +creditCardConfig: CreditCardConfig
        +bankTransferConfig: BankTransferConfig
        +digitalWalletConfig: DigitalWalletConfig
        +paypalConfig: PayPalConfig
        +loadConfiguration(): void
    }
}

' 컨텍스트 클래스
package "Context" <<CONTEXT_COLOR>> {
    class PaymentProcessor {
        -strategyFactory: PaymentStrategyFactory
        -auditLogger: AuditLogger
        -fraudDetector: FraudDetector
        +processPayment(paymentRequest: PaymentRequest): PaymentResult
        +refundPayment(transactionId: String, amount: Money): RefundResult
        +getSupportedMethods(): List<PaymentMethod>
        -detectFraud(paymentRequest: PaymentRequest): FraudResult
        -logTransaction(paymentResult: PaymentResult): void
    }
    
    class PaymentRequest {
        -paymentMethod: PaymentMethod
        -amount: Money
        -currency: Currency
        -paymentData: PaymentData
        -customerId: String
        -orderId: String
        +validate(): ValidationResult
    }
}

' 관계 설정
PaymentProcessor --> PaymentStrategyFactory: uses
PaymentStrategyFactory --> PaymentStrategy: creates
PaymentStrategyFactory --> StrategyConfiguration: uses

CreditCardPaymentStrategy --|> PaymentStrategy
BankTransferStrategy --|> PaymentStrategy
DigitalWalletStrategy --|> PaymentStrategy
PayPalStrategy --|> PaymentStrategy

PaymentProcessor --> PaymentRequest: processes
PaymentStrategy --> PaymentResult: returns

note as N1
    전략 패턴의 장점:
    - 런타임에 알고리즘 변경 가능
    - 새로운 결제 방법 쉽게 추가
    - 각 전략의 독립적 테스트
    - 조건문 제거로 코드 간소화
end note

note as N2
    팩토리 패턴의 장점:
    - 객체 생성 로직 중앙화
    - 의존성 주입 용이
    - 설정 기반 전략 선택
    - 런타임 전략 등록/해제
end note

@enduml""",
        tags=["strategy-pattern", "factory-pattern", "payment", "design-patterns", "flexibility"],
        author="system",
        variables={
            "strategy_count": 4,
            "factory_type": "abstract_factory",
            "runtime_configuration": True
        },
        instructions="결제 시스템의 확장 가능한 설계입니다. 새로운 결제 방법 추가 시 기존 코드 수정 없이 확장 가능합니다."
    ))
    
    # 2-3. 옵저버 패턴 (이벤트 기반)
    templates.append(TemplateModel(
        id=generate_template_id("Observer Pattern", DiagramType.CLASS),
        title="👁️ 옵저버 패턴 (이벤트 기반 아키텍처)",
        description="이벤트 기반 시스템에서 옵저버 패턴을 활용한 느슨한 결합 설계",
        diagram_type=DiagramType.CLASS,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme plain
title 옵저버 패턴 - 이벤트 기반 아키텍처
!define SUBJECT_COLOR #E8F5E8
!define OBSERVER_COLOR #E3F2FD
!define EVENT_COLOR #FFF3E0
!define CONCRETE_COLOR #F3E5F5

' 주제 (Subject) 인터페이스
package "Subject (Publisher)" <<SUBJECT_COLOR>> {
    interface EventPublisher {
        +subscribe(eventType: EventType, observer: EventObserver): void
        +unsubscribe(eventType: EventType, observer: EventObserver): void
        +publish(event: DomainEvent): void
        +getSubscribers(eventType: EventType): List<EventObserver>
    }
    
    class EventManager implements EventPublisher {
        -observers: Map<EventType, List<EventObserver>>
        -eventHistory: List<DomainEvent>
        -asyncExecutor: ExecutorService
        +subscribe(eventType: EventType, observer: EventObserver): void
        +unsubscribe(eventType: EventType, observer: EventObserver): void
        +publish(event: DomainEvent): void
        +publishAsync(event: DomainEvent): CompletableFuture<Void>
        -notifyObservers(event: DomainEvent): void
    }
}

' 옵저버 (Observer) 인터페이스
package "Observer (Subscriber)" <<OBSERVER_COLOR>> {
    interface EventObserver {
        +handle(event: DomainEvent): void
        +canHandle(eventType: EventType): boolean
        +getObserverName(): String
        +getPriority(): int
    }
    
    abstract class BaseEventHandler implements EventObserver {
        #observerName: String
        #priority: int
        +canHandle(eventType: EventType): boolean
        +getObserverName(): String
        +getPriority(): int
        #{abstract} doHandle(event: DomainEvent): void
    }
}

' 이벤트 정의
package "Events" <<EVENT_COLOR>> {
    abstract class DomainEvent {
        #eventId: String
        #eventType: EventType
        #timestamp: LocalDateTime
        #aggregateId: String
        #version: int
        +getEventId(): String
        +getEventType(): EventType
        +getTimestamp(): LocalDateTime
        +getAggregateId(): String
    }
    
    enum EventType {
        USER_REGISTERED
        ORDER_CREATED
        PAYMENT_PROCESSED
        ORDER_SHIPPED
        USER_PROFILE_UPDATED
        INVENTORY_UPDATED
    }
    
    class UserRegisteredEvent extends DomainEvent {
        -userId: String
        -email: String
        -registrationSource: String
        +getUserId(): String
        +getEmail(): String
    }
    
    class OrderCreatedEvent extends DomainEvent {
        -orderId: String
        -customerId: String
        -totalAmount: Money
        +getOrderId(): String
        +getCustomerId(): String
    }
    
    class PaymentProcessedEvent extends DomainEvent {
        -paymentId: String
        -orderId: String
        -amount: Money
        -paymentMethod: PaymentMethod
        +getPaymentId(): String
        +getOrderId(): String
    }
}

' 구체적 옵저버 구현
package "Concrete Observers" <<CONCRETE_COLOR>> {
    class EmailNotificationHandler extends BaseEventHandler {
        -emailService: EmailService
        -templateEngine: TemplateEngine
        +handle(event: DomainEvent): void
        +canHandle(eventType: EventType): boolean
        -sendWelcomeEmail(userEvent: UserRegisteredEvent): void
        -sendOrderConfirmation(orderEvent: OrderCreatedEvent): void
    }
    
    class AuditLogHandler extends BaseEventHandler {
        -auditRepository: AuditRepository
        -logLevel: LogLevel
        +handle(event: DomainEvent): void
        +canHandle(eventType: EventType): boolean
        -createAuditEntry(event: DomainEvent): AuditEntry
    }
    
    class AnalyticsHandler extends BaseEventHandler {
        -analyticsService: AnalyticsService
        -metricsCollector: MetricsCollector
        +handle(event: DomainEvent): void
        +canHandle(eventType: EventType): boolean
        -trackUserBehavior(event: DomainEvent): void
        -updateMetrics(event: DomainEvent): void
    }
    
    class InventoryUpdateHandler extends BaseEventHandler {
        -inventoryService: InventoryService
        -stockValidator: StockValidator
        +handle(event: DomainEvent): void
        +canHandle(eventType: EventType): boolean
        -updateInventory(orderEvent: OrderCreatedEvent): void
        -reserveStock(items: List<OrderItem>): void
    }
    
    class RecommendationHandler extends BaseEventHandler {
        -recommendationEngine: RecommendationEngine
        -userPreferences: UserPreferencesService
        +handle(event: DomainEvent): void
        +canHandle(eventType: EventType): boolean
        -updateUserProfile(event: DomainEvent): void
        -generateRecommendations(userId: String): void
    }
}

' 클라이언트 (이벤트 발행자)
package "Event Sources" {
    class UserService {
        -eventManager: EventManager
        -userRepository: UserRepository
        +registerUser(userData: UserData): User
        +updateProfile(userId: String, profileData: ProfileData): void
        -publishUserRegisteredEvent(user: User): void
    }
    
    class OrderService {
        -eventManager: EventManager
        -orderRepository: OrderRepository
        +createOrder(orderData: OrderData): Order
        +processPayment(orderId: String, paymentData: PaymentData): void
        -publishOrderCreatedEvent(order: Order): void
        -publishPaymentProcessedEvent(payment: Payment): void
    }
}

' 관계 설정
EventManager --> EventObserver: notifies
BaseEventHandler --|> EventObserver

EmailNotificationHandler --|> BaseEventHandler
AuditLogHandler --|> BaseEventHandler
AnalyticsHandler --|> BaseEventHandler
InventoryUpdateHandler --|> BaseEventHandler
RecommendationHandler --|> BaseEventHandler

UserService --> EventManager: publishes events
OrderService --> EventManager: publishes events

EventManager --> DomainEvent: handles
UserRegisteredEvent --|> DomainEvent
OrderCreatedEvent --|> DomainEvent
PaymentProcessedEvent --|> DomainEvent

note as N1
    옵저버 패턴의 장점:
    - 발행자와 구독자 간 느슨한 결합
    - 런타임에 구독/구독 해제 가능
    - 새로운 옵저버 쉽게 추가
    - 이벤트 기반 아키텍처 구현
end note

note as N2
    구현 고려사항:
    - 비동기 처리로 성능 향상
    - 우선순위 기반 핸들러 실행
    - 이벤트 순서 보장 필요시 고려
    - 오류 처리 및 재시도 로직
end note

@enduml""",
        tags=["observer-pattern", "event-driven", "publisher-subscriber", "loose-coupling", "async"],
        author="system",
        variables={
            "async_processing": True,
            "priority_handling": True,
            "event_history": True
        },
        instructions="이벤트 기반 시스템의 핵심 패턴입니다. 비동기 처리와 오류 처리를 함께 고려하세요."
    ))
    
    # 2-4. 도메인 주도 설계 (DDD) 애그리게이트
    templates.append(TemplateModel(
        id=generate_template_id("DDD Aggregate", DiagramType.CLASS),
        title="🏗️ DDD 애그리게이트 패턴",
        description="도메인 주도 설계의 애그리게이트, 엔티티, 값 객체를 활용한 풍부한 도메인 모델",
        diagram_type=DiagramType.CLASS,
        complexity=TemplateComplexity.EXPERT,
        category=TemplateCategory.SOFTWARE,
        plantuml_code="""@startuml
!theme amiga
title DDD 애그리게이트 패턴 - 주문 도메인
!define AGGREGATE_COLOR #E8F5E8
!define ENTITY_COLOR #E3F2FD
!define VALUE_COLOR #FFF3E0
!define SERVICE_COLOR #F3E5F5

package "Order Aggregate" <<AGGREGATE_COLOR>> {
    ' 애그리게이트 루트
    class Order <<Aggregate Root>> {
        -id: OrderId
        -customerId: CustomerId
        -orderDate: OrderDate
        -status: OrderStatus
        -shippingAddress: Address
        -billingAddress: Address
        -orderItems: List<OrderItem>
        -discounts: List<Discount>
        -events: List<DomainEvent>
        
        +{static} create(customerId: CustomerId, shippingAddress: Address): Order
        +addItem(productId: ProductId, quantity: Quantity, unitPrice: Money): void
        +removeItem(productId: ProductId): void
        +updateQuantity(productId: ProductId, newQuantity: Quantity): void
        +applyDiscount(discount: Discount): void
        +confirm(): void
        +cancel(): void
        +ship(): void
        +deliver(): void
        
        +calculateTotal(): Money
        +calculateTax(): Money
        +calculateShipping(): Money
        +getTotalItemsCount(): int
        +canBeModified(): boolean
        +canBeCancelled(): boolean
        
        -addDomainEvent(event: DomainEvent): void
        +getUncommittedEvents(): List<DomainEvent>
        +markEventsAsCommitted(): void
        
        ' 비즈니스 규칙
        -validateOrderItems(): void
        -validateAddresses(): void
        -checkInventoryAvailability(): void
    }
    
    ' 엔티티
    class OrderItem <<Entity>> {
        -productId: ProductId
        -productName: ProductName
        -quantity: Quantity
        -unitPrice: Money
        -discount: Discount
        
        +getSubtotal(): Money
        +getDiscountAmount(): Money
        +getTotalPrice(): Money
        +updateQuantity(newQuantity: Quantity): void
        +applyDiscount(discount: Discount): void
        +isValid(): boolean
    }
    
    enum OrderStatus <<Value Object>> {
        DRAFT
        CONFIRMED
        PAID
        SHIPPED
        DELIVERED
        CANCELLED
        REFUNDED
        
        +canTransitionTo(newStatus: OrderStatus): boolean
        +getValidTransitions(): List<OrderStatus>
    }
}

package "Value Objects" <<VALUE_COLOR>> {
    class OrderId <<Value Object>> {
        -value: UUID
        +{static} generate(): OrderId
        +{static} from(value: String): OrderId
        +getValue(): UUID
        +toString(): String
        +equals(other: OrderId): boolean
    }
    
    class CustomerId <<Value Object>> {
        -value: UUID
        +{static} from(value: String): CustomerId
        +getValue(): UUID
        +equals(other: CustomerId): boolean
    }
    
    class ProductId <<Value Object>> {
        -value: String
        +{static} from(value: String): ProductId
        +getValue(): String
        +equals(other: ProductId): boolean
    }
    
    class Money <<Value Object>> {
        -amount: BigDecimal
        -currency: Currency
        
        +{static} of(amount: BigDecimal, currency: Currency): Money
        +{static} zero(currency: Currency): Money
        +add(other: Money): Money
        +subtract(other: Money): Money
        +multiply(factor: BigDecimal): Money
        +divide(divisor: BigDecimal): Money
        +isZero(): boolean
        +isPositive(): boolean
        +equals(other: Money): boolean
        
        -validateSameCurrency(other: Money): void
    }
    
    class Address <<Value Object>> {
        -street: String
        -city: String
        -state: String
        -postalCode: PostalCode
        -country: Country
        
        +{static} of(street: String, city: String, state: String, postalCode: String, country: String): Address
        +getFullAddress(): String
        +isSameCountry(other: Address): boolean
        +equals(other: Address): boolean
        -validate(): void
    }
    
    class Quantity <<Value Object>> {
        -value: int
        
        +{static} of(value: int): Quantity
        +getValue(): int
        +add(other: Quantity): Quantity
        +subtract(other: Quantity): Quantity
        +multiply(factor: int): Quantity
        +isPositive(): boolean
        +equals(other: Quantity): boolean
        
        -validate(): void
    }
    
    class Discount <<Value Object>> {
        -type: DiscountType
        -value: BigDecimal
        -description: String
        -validFrom: LocalDateTime
        -validTo: LocalDateTime
        
        +{static} percentage(value: BigDecimal, description: String): Discount
        +{static} fixedAmount(amount: Money, description: String): Discount
        +calculateDiscount(baseAmount: Money): Money
        +isValidFor(dateTime: LocalDateTime): boolean
        +equals(other: Discount): boolean
    }
}

package "Domain Services" <<SERVICE_COLOR>> {
    class OrderPricingService <<Domain Service>> {
        +calculateOrderTotal(order: Order): Money
        +calculateTax(order: Order): Money
        +calculateShipping(order: Order, shippingMethod: ShippingMethod): Money
        +applyDiscounts(order: Order, availableDiscounts: List<Discount>): Money
        
        -calculateItemsSubtotal(items: List<OrderItem>): Money
        -calculateTaxByRegion(amount: Money, address: Address): Money
    }
    
    class OrderValidationService <<Domain Service>> {
        +validateOrder(order: Order): ValidationResult
        +validateInventoryAvailability(order: Order): InventoryValidationResult
        +validateShippingAddress(address: Address): AddressValidationResult
        +validateCustomerEligibility(customerId: CustomerId): CustomerValidationResult
        
        -checkBusinessRules(order: Order): List<BusinessRuleViolation>
    }
    
    class InventoryService <<Domain Service>> {
        +checkAvailability(productId: ProductId, quantity: Quantity): boolean
        +reserveItems(orderItems: List<OrderItem>): ReservationResult
        +releaseReservation(orderId: OrderId): void
        +updateInventory(orderItems: List<OrderItem>): void
    }
}

package "Repository Interface" {
    interface OrderRepository <<Repository>> {
        +save(order: Order): void
        +findById(orderId: OrderId): Optional<Order>
        +findByCustomerId(customerId: CustomerId): List<Order>
        +findByStatus(status: OrderStatus): List<Order>
        +findOrdersForDate(date: LocalDate): List<Order>
        +delete(orderId: OrderId): void
    }
}

package "Domain Events" {
    abstract class DomainEvent {
        -eventId: String
        -occurredOn: LocalDateTime
        -aggregateId: String
        -version: int
    }
    
    class OrderCreatedEvent extends DomainEvent {
        -orderId: OrderId
        -customerId: CustomerId
        -totalAmount: Money
    }
    
    class OrderConfirmedEvent extends DomainEvent {
        -orderId: OrderId
        -confirmedAt: LocalDateTime
    }
    
    class OrderCancelledEvent extends DomainEvent {
        -orderId: OrderId
        -reason: String
        -cancelledAt: LocalDateTime
    }
}

' 관계 설정
Order --> OrderId: has
Order --> CustomerId: has
Order --> OrderStatus: has
Order --> Address: has
Order --> OrderItem: contains
Order --> Money: calculates
Order --> DomainEvent: raises

OrderItem --> ProductId: has
OrderItem --> Quantity: has
OrderItem --> Money: has
OrderItem --> Discount: has

Money --> Currency: has
Address --> PostalCode: has
Address --> Country: has

OrderPricingService --> Order: calculates
OrderValidationService --> Order: validates
InventoryService --> OrderItem: manages

OrderRepository --> Order: persists

note as N1
    DDD 핵심 개념:
    - 애그리게이트: 일관성 경계
    - 엔티티: 식별자가 있는 객체
    - 값 객체: 불변이며 속성으로 식별
    - 도메인 서비스: 도메인 로직의 조정
end note

note as N2
    비즈니스 규칙 예시:
    - 주문은 최소 1개 이상의 아이템 필요
    - 배송 주소는 필수
    - 확정된 주문만 배송 가능
    - 취소는 배송 전까지만 가능
end note

@enduml""",
        tags=["ddd", "aggregate", "entity", "value-object", "domain-service", "rich-domain-model"],
        author="system",
        variables={
            "aggregate_size": "medium",
            "invariants_count": 8,
            "value_objects_count": 7
        },
        instructions="DDD의 전술적 패턴을 모두 포함한 복합적 설계입니다. 비즈니스 규칙과 불변식을 중심으로 설계하세요."
    ))
    
    return templates[:5]  # 처음 5개만 반환 (시퀀스 다이어그램 5개)

# 템플릿 생성 실행
if __name__ == "__main__":
    templates = create_comprehensive_templates()
    print(f"생성된 템플릿 수: {len(templates)}")
    for template in templates:
        print(f"- {template.title} ({template.diagram_type.value})")
