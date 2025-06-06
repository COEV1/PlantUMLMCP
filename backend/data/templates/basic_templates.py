"""
기본 PlantUML 템플릿 20개 생성 스크립트
다양한 다이어그램 타입별로 실용적인 템플릿 제공
"""

from datetime import datetime
from backend.models.template import (
    TemplateModel,
    DiagramType,
    TemplateCategory,
    TemplateComplexity,
    generate_template_id
)

def create_basic_templates():
    """기본 템플릿 20개 생성"""
    templates = []
    
    # 1. 시퀀스 다이어그램 (4개)
    templates.extend([
        # 1-1. 기본 API 호출
        TemplateModel(
            id=generate_template_id("Basic API Call", DiagramType.SEQUENCE),
            title="기본 API 호출 시퀀스",
            description="클라이언트-서버-데이터베이스 간 기본적인 API 호출 흐름을 보여주는 시퀀스 다이어그램",
            diagram_type=DiagramType.SEQUENCE,
            category=TemplateCategory.SOFTWARE,
            complexity=TemplateComplexity.BEGINNER,
            plantuml_code="""@startuml
!theme plain
title Basic API Call Sequence

actor User
participant "Web App" as Web
participant "API Server" as API
database "Database" as DB

User -> Web: Request data
Web -> API: GET /api/data
API -> DB: SELECT * FROM table
DB --> API: Data rows
API --> Web: JSON response
Web --> User: Display data

@enduml""",
            tags=["api", "basic", "web", "database", "interaction"],
            author="system",
            variables={
                "actors": ["User", "Web App", "API Server", "Database"],
                "show_footbox": True
            },
            instructions="API 호출 패턴의 기본 템플릿입니다. 액터와 메시지를 필요에 따라 수정하세요.",
            is_featured=True,
            usage_count=0,
            rating=4.5
        ),
        
        # 1-2. 사용자 인증 프로세스
        TemplateModel(
            id=generate_template_id("User Authentication", DiagramType.SEQUENCE),
            title="사용자 인증 프로세스",
            description="로그인부터 토큰 발급까지 사용자 인증 전체 프로세스",
            diagram_type=DiagramType.SEQUENCE,
            category=TemplateCategory.SOFTWARE,
            complexity=TemplateComplexity.INTERMEDIATE,
            plantuml_code="""@startuml
!theme aws-orange
title User Authentication Process

actor User
participant "Login Form" as Form
participant "Auth Service" as Auth
participant "Token Store" as Token
database "User DB" as DB

User -> Form: Enter credentials
Form -> Auth: POST /login
Auth -> DB: Validate credentials
alt Valid credentials
    DB --> Auth: User data
    Auth -> Token: Generate JWT
    Token --> Auth: JWT token
    Auth --> Form: Success + Token
    Form --> User: Redirect to dashboard
else Invalid credentials
    DB --> Auth: Invalid
    Auth --> Form: Error message
    Form --> User: Show error
end

@enduml""",
            tags=["authentication", "security", "jwt", "login", "process"],
            author="system",
            variables={
                "auth_method": "JWT",
                "validation_steps": True
            },
            instructions="인증 프로세스의 표준 패턴입니다. JWT 대신 다른 방식으로 변경 가능합니다."
        ),
        
        # 1-3. 결제 처리 워크플로우  
        TemplateModel(
            id=generate_template_id("Payment Processing", DiagramType.SEQUENCE),
            title="온라인 결제 처리 워크플로우",
            description="전자상거래에서 결제 요청부터 완료까지의 전체 워크플로우",
            diagram_type=DiagramType.SEQUENCE,
            category=TemplateCategory.BUSINESS,
            complexity=TemplateComplexity.ADVANCED,
            plantuml_code="""@startuml
!theme blueprint
title Payment Processing Workflow

actor Customer
participant "Shopping Cart" as Cart
participant "Payment Gateway" as Gateway
participant "Bank API" as Bank
participant "Order Service" as Order
database "Transaction DB" as TxDB

Customer -> Cart: Checkout
Cart -> Gateway: Initialize payment
Gateway -> Bank: Validate card
Bank --> Gateway: Card valid

Gateway -> Bank: Process payment
alt Payment successful
    Bank --> Gateway: Payment confirmed
    Gateway -> TxDB: Log transaction
    Gateway -> Order: Create order
    Order --> Gateway: Order ID
    Gateway --> Cart: Success
    Cart --> Customer: Order confirmation
else Payment failed
    Bank --> Gateway: Payment declined
    Gateway --> Cart: Payment error
    Cart --> Customer: Error message
end

@enduml""",
            tags=["payment", "ecommerce", "transaction", "business", "workflow"],
            author="system",
            variables={
                "payment_methods": ["card", "bank", "wallet"],
                "error_handling": True
            },
            instructions="결제 시스템의 표준 워크플로우입니다. 결제 수단에 따라 흐름을 조정하세요."
        ),
        
        # 1-4. 마이크로서비스 통신
        TemplateModel(
            id=generate_template_id("Microservice Communication", DiagramType.SEQUENCE),
            title="마이크로서비스 간 통신",
            description="분산 시스템에서 여러 마이크로서비스 간의 비동기 통신 패턴",
            diagram_type=DiagramType.SEQUENCE,
            category=TemplateCategory.SOFTWARE,
            complexity=TemplateComplexity.EXPERT,
            plantuml_code="""@startuml
!theme carbon-gray
title Microservice Communication Pattern

participant "API Gateway" as Gateway
participant "User Service" as UserSvc
participant "Order Service" as OrderSvc
participant "Payment Service" as PaySvc
participant "Notification Service" as NotifSvc
queue "Message Queue" as Queue

Gateway -> UserSvc: GET /user/profile
UserSvc --> Gateway: User data

Gateway -> OrderSvc: POST /orders
OrderSvc -> PaySvc: Process payment
PaySvc --> OrderSvc: Payment result

alt Payment successful
    OrderSvc -> Queue: Order created event
    Queue -> NotifSvc: Send notification
    NotifSvc -> UserSvc: Get user contact
    UserSvc --> NotifSvc: Contact info
    NotifSvc -> NotifSvc: Send email/SMS
else Payment failed
    OrderSvc -> Queue: Payment failed event
    Queue -> NotifSvc: Send failure notification
end

OrderSvc --> Gateway: Order status
Gateway --> Gateway: Response

@enduml""",
            tags=["microservices", "async", "messaging", "distributed", "architecture"],
            author="system",
            variables={
                "services": ["user", "order", "payment", "notification"],
                "async_messaging": True
            },
            instructions="마이크로서비스 아키텍처의 통신 패턴입니다. 서비스 수에 따라 복잡도가 달라집니다."
        )
    ])
    
    return templates
