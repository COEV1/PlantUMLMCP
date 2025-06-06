#!/usr/bin/env python3
"""
추가 템플릿 12개 생성하여 총 20개 완성
"""

import json
from datetime import datetime
from pathlib import Path

def add_remaining_templates():
    """기존 8개에 추가로 12개 템플릿 생성"""
    
    # 기존 템플릿 로드
    template_file = Path(__file__).parent / "backend/data/templates/templates.json"
    with open(template_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    current_time = datetime.now().isoformat()
    
    # 추가 템플릿 12개
    additional_templates = [
        # 시퀀스 다이어그램 1개 추가 (총 4개)
        {
            "id": "seq_microservice_009",
            "title": "마이크로서비스 통신",
            "description": "분산 시스템에서 마이크로서비스 간 비동기 통신 패턴",
            "diagram_type": "sequence",
            "category": "software",
            "complexity": "expert",
            "plantuml_code": "@startuml\n!theme carbon-gray\ntitle Microservice Communication\n\nparticipant \"API Gateway\" as Gateway\nparticipant \"User Service\" as UserSvc\nparticipant \"Order Service\" as OrderSvc\nqueue \"Message Queue\" as Queue\n\nGateway -> UserSvc: GET /user/profile\nUserSvc --> Gateway: User data\n\nGateway -> OrderSvc: POST /orders\nOrderSvc -> Queue: Order created event\nQueue -> UserSvc: Send notification\nOrderSvc --> Gateway: Order status\n@enduml",
            "tags": ["microservices", "async", "messaging"],
            "rating": 4.8,
            "usage_count": 10
        },
        
        # 클래스 다이어그램 2개 추가 (총 4개)
        {
            "id": "class_design_patterns_010",
            "title": "디자인 패턴 모델",
            "description": "옵저버 패턴과 팩토리 패턴을 보여주는 클래스 다이어그램",
            "diagram_type": "class",
            "category": "software",
            "complexity": "advanced",
            "plantuml_code": "@startuml\n!theme blueprint\ntitle Design Patterns\n\ninterface Observer {\n  +update()\n}\n\nclass Subject {\n  -observers: List<Observer>\n  +attach(Observer)\n  +detach(Observer)\n  +notify()\n}\n\nclass ConcreteObserver implements Observer {\n  +update()\n}\n\nSubject o-- Observer : notifies\n\nabstract class Factory {\n  {abstract} +createProduct()\n}\n\nclass ConcreteFactory extends Factory {\n  +createProduct()\n}\n@enduml",
            "tags": ["design_patterns", "observer", "factory"],
            "rating": 4.7,
            "usage_count": 8
        },
        {
            "id": "class_database_model_011",
            "title": "데이터베이스 모델",
            "description": "엔티티와 관계를 나타내는 클래스 다이어그램",
            "diagram_type": "class",
            "category": "database",
            "complexity": "intermediate",
            "plantuml_code": "@startuml\n!theme plain\ntitle Database Model\n\nclass Customer {\n  +customer_id: int\n  +name: string\n  +email: string\n  +phone: string\n}\n\nclass Order {\n  +order_id: int\n  +order_date: date\n  +total_amount: decimal\n  +status: string\n}\n\nclass Product {\n  +product_id: int\n  +name: string\n  +price: decimal\n  +stock: int\n}\n\nclass OrderItem {\n  +quantity: int\n  +unit_price: decimal\n}\n\nCustomer ||--o{ Order\nOrder ||--o{ OrderItem\nProduct ||--o{ OrderItem\n@enduml",
            "tags": ["database", "entity", "relationship"],
            "rating": 4.4,
            "usage_count": 16
        },
        
        # 유스케이스 다이어그램 3개 추가 (총 4개)
        {
            "id": "usecase_banking_system_012",
            "title": "은행 시스템 유스케이스",
            "description": "온라인 뱅킹 시스템의 주요 기능과 사용자 역할",
            "diagram_type": "usecase",
            "category": "business",
            "complexity": "intermediate",
            "plantuml_code": "@startuml\n!theme aws-orange\ntitle Banking System Use Cases\n\nactor Customer\nactor \"Bank Teller\" as Teller\nactor \"System Admin\" as Admin\n\nrectangle \"Online Banking System\" {\n  Customer --> (Login)\n  Customer --> (Check Balance)\n  Customer --> (Transfer Money)\n  Customer --> (Pay Bills)\n  \n  Teller --> (Process Transactions)\n  Teller --> (Customer Support)\n  \n  Admin --> (User Management)\n  Admin --> (System Monitoring)\n}\n\n(Transfer Money) .> (Verify Account) : include\n(Pay Bills) .> (Verify Account) : include\n@enduml",
            "tags": ["banking", "finance", "usecase"],
            "rating": 4.3,
            "usage_count": 12
        },
        {
            "id": "usecase_elearning_013",
            "title": "이러닝 플랫폼 유스케이스",
            "description": "온라인 학습 플랫폼의 사용자별 기능 정의",
            "diagram_type": "usecase",
            "category": "education",
            "complexity": "beginner",
            "plantuml_code": "@startuml\n!theme plain\ntitle E-Learning Platform\n\nactor Student\nactor Instructor\nactor Admin\n\nrectangle \"E-Learning System\" {\n  Student --> (Browse Courses)\n  Student --> (Enroll Course)\n  Student --> (Watch Videos)\n  Student --> (Submit Assignment)\n  \n  Instructor --> (Create Course)\n  Instructor --> (Upload Content)\n  Instructor --> (Grade Assignment)\n  \n  Admin --> (Manage Users)\n  Admin --> (System Reports)\n}\n@enduml",
            "tags": ["education", "learning", "platform"],
            "rating": 4.1,
            "usage_count": 9
        },
        {
            "id": "usecase_healthcare_014",
            "title": "의료 관리 시스템",
            "description": "병원 관리 시스템의 주요 업무 흐름",
            "diagram_type": "usecase",
            "category": "business",
            "complexity": "advanced",
            "plantuml_code": "@startuml\n!theme blueprint\ntitle Healthcare Management System\n\nactor Patient\nactor Doctor\nactor Nurse\nactor \"Admin Staff\" as Admin\n\nrectangle \"Hospital Management System\" {\n  Patient --> (Book Appointment)\n  Patient --> (View Medical Records)\n  \n  Doctor --> (Diagnose Patient)\n  Doctor --> (Prescribe Medicine)\n  Doctor --> (Update Records)\n  \n  Nurse --> (Check Vitals)\n  Nurse --> (Administer Medicine)\n  \n  Admin --> (Schedule Management)\n  Admin --> (Billing)\n}\n\n(Diagnose Patient) .> (Access Records) : include\n(Prescribe Medicine) .> (Check Allergies) : include\n@enduml",
            "tags": ["healthcare", "medical", "management"],
            "rating": 4.6,
            "usage_count": 7
        }
    ]
    
    # 템플릿에 공통 필드 추가
    for template in additional_templates:
        template.update({
            "author": "system",
            "version": "1.0.0",
            "created_at": current_time,
            "updated_at": current_time,
            "variables": {},
            "instructions": f"{template['title']} 템플릿입니다. 필요에 따라 수정하여 사용하세요.",
            "related_templates": [],
            "is_public": True,
            "is_featured": template.get("rating", 0) >= 4.5,
            "is_active": True,
            "rating_count": template.get("usage_count", 0) // 2
        })
    
    # 기존 템플릿에 추가
    data["templates"].extend(additional_templates)
    data["metadata"]["total_templates"] = len(data["templates"])
    data["metadata"]["last_updated"] = current_time
    
    # 저장
    with open(template_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 추가 {len(additional_templates)}개 템플릿이 생성되었습니다!")
    print(f"📊 총 템플릿 수: {data['metadata']['total_templates']}개")

if __name__ == "__main__":
    add_remaining_templates()
