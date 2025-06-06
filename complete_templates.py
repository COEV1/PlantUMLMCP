#!/usr/bin/env python3
"""
최종 6개 템플릿 추가하여 총 20개 완성
"""

import json
from datetime import datetime
from pathlib import Path

def complete_templates():
    """최종 6개 템플릿 추가"""
    
    # 기존 템플릿 로드
    template_file = Path(__file__).parent / "backend/data/templates/templates.json"
    with open(template_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    current_time = datetime.now().isoformat()
    
    # 최종 6개 템플릿
    final_templates = [
        # 액티비티 다이어그램 3개 추가 (총 4개)
        {
            "id": "activity_software_dev_015",
            "title": "소프트웨어 개발 프로세스",
            "description": "애자일 소프트웨어 개발의 스프린트 프로세스",
            "diagram_type": "activity",
            "category": "project",
            "complexity": "intermediate",
            "plantuml_code": "@startuml\n!theme aws-orange\ntitle Software Development Process\n\nstart\n:Sprint Planning;\n:Create User Stories;\nrepeat\n  :Daily Standup;\n  :Development Work;\n  :Code Review;\n  :Testing;\nrepeat while (Sprint Duration?) is (Continue)\n:Sprint Review;\n:Retrospective;\nif (Release Ready?) then (yes)\n  :Deploy to Production;\nelse (no)\n  :Bug Fixes;\nendif\nstop\n@enduml",
            "tags": ["agile", "development", "sprint"],
            "rating": 4.5,
            "usage_count": 11
        },
        {
            "id": "activity_customer_support_016", 
            "title": "고객 지원 프로세스",
            "description": "티켓 접수부터 해결까지의 고객 지원 워크플로우",
            "diagram_type": "activity",
            "category": "business",
            "complexity": "beginner",
            "plantuml_code": "@startuml\n!theme plain\ntitle Customer Support Process\n\nstart\n:Receive Ticket;\n:Assign Priority;\nif (Urgent?) then (yes)\n  :Escalate to Senior;\nelse (no)\n  :Normal Queue;\nendif\n:Analyze Issue;\nif (Known Solution?) then (yes)\n  :Apply Solution;\nelse (no)\n  :Research & Investigate;\n  :Develop Solution;\nendif\n:Test Solution;\n:Contact Customer;\n:Close Ticket;\nstop\n@enduml",
            "tags": ["support", "customer_service", "helpdesk"],
            "rating": 4.2,
            "usage_count": 13
        },
        {
            "id": "activity_recruitment_017",
            "title": "채용 프로세스",
            "description": "인재 채용의 전체 프로세스 흐름",
            "diagram_type": "activity", 
            "category": "business",
            "complexity": "intermediate",
            "plantuml_code": "@startuml\n!theme blueprint\ntitle Recruitment Process\n\nstart\n:Job Posting;\n:Receive Applications;\n:Resume Screening;\nif (Qualified?) then (yes)\n  :Phone Interview;\n  if (Passed?) then (yes)\n    :Technical Interview;\n    if (Passed?) then (yes)\n      :Final Interview;\n      if (Approved?) then (yes)\n        :Job Offer;\n        :Onboarding;\n      else (no)\n        :Send Rejection;\n      endif\n    else (no)\n      :Send Rejection;\n    endif\n  else (no)\n    :Send Rejection;\n  endif\nelse (no)\n  :Send Rejection;\nendif\nstop\n@enduml",
            "tags": ["hr", "recruitment", "hiring"],
            "rating": 4.3,
            "usage_count": 8
        },
        
        # 컴포넌트 다이어그램 3개 추가 (총 4개)
        {
            "id": "component_microservice_arch_018",
            "title": "마이크로서비스 아키텍처",
            "description": "클라우드 네이티브 마이크로서비스 컴포넌트 구성",
            "diagram_type": "component",
            "category": "software",
            "complexity": "expert",
            "plantuml_code": "@startuml\n!theme carbon-gray\ntitle Microservice Architecture\n\npackage \"API Layer\" {\n  [API Gateway]\n  [Load Balancer]\n}\n\npackage \"Services\" {\n  [User Service]\n  [Order Service]\n  [Payment Service]\n  [Notification Service]\n}\n\npackage \"Data Layer\" {\n  [User DB]\n  [Order DB]\n  [Payment DB]\n  [Message Queue]\n}\n\npackage \"Infrastructure\" {\n  [Service Discovery]\n  [Config Server]\n  [Monitoring]\n}\n\n[Load Balancer] --> [API Gateway]\n[API Gateway] --> [User Service]\n[API Gateway] --> [Order Service]\n[User Service] --> [User DB]\n[Order Service] --> [Order DB]\n[Payment Service] --> [Payment DB]\n[Notification Service] --> [Message Queue]\n@enduml",
            "tags": ["microservices", "cloud", "architecture"],
            "rating": 4.9,
            "usage_count": 6
        },
        {
            "id": "component_iot_system_019",
            "title": "IoT 시스템 아키텍처",
            "description": "IoT 디바이스와 클라우드 연동 시스템 구성",
            "diagram_type": "component",
            "category": "system",
            "complexity": "advanced",
            "plantuml_code": "@startuml\n!theme blueprint\ntitle IoT System Architecture\n\npackage \"Device Layer\" {\n  [Sensors]\n  [Actuators]\n  [Gateway]\n}\n\npackage \"Communication\" {\n  [MQTT Broker]\n  [HTTP API]\n}\n\npackage \"Processing\" {\n  [Data Ingestion]\n  [Stream Processing]\n  [Analytics Engine]\n}\n\npackage \"Storage\" {\n  [Time Series DB]\n  [Data Lake]\n}\n\npackage \"Applications\" {\n  [Dashboard]\n  [Mobile App]\n  [Alert System]\n}\n\n[Sensors] --> [Gateway]\n[Gateway] --> [MQTT Broker]\n[MQTT Broker] --> [Data Ingestion]\n[Data Ingestion] --> [Stream Processing]\n[Stream Processing] --> [Time Series DB]\n[Analytics Engine] --> [Dashboard]\n@enduml",
            "tags": ["iot", "sensors", "cloud"],
            "rating": 4.4,
            "usage_count": 5
        },
        {
            "id": "component_security_arch_020",
            "title": "보안 아키텍처",
            "description": "엔터프라이즈 보안 시스템의 컴포넌트 구성",
            "diagram_type": "component",
            "category": "system",
            "complexity": "expert",
            "plantuml_code": "@startuml\n!theme aws-orange\ntitle Security Architecture\n\npackage \"Perimeter Security\" {\n  [Firewall]\n  [WAF]\n  [DDoS Protection]\n}\n\npackage \"Identity & Access\" {\n  [Identity Provider]\n  [Single Sign-On]\n  [Multi-Factor Auth]\n}\n\npackage \"Application Security\" {\n  [API Security]\n  [Code Scanner]\n  [Runtime Protection]\n}\n\npackage \"Data Security\" {\n  [Encryption Service]\n  [Key Management]\n  [Data Loss Prevention]\n}\n\npackage \"Monitoring\" {\n  [SIEM]\n  [Threat Detection]\n  [Incident Response]\n}\n\n[Firewall] --> [WAF]\n[WAF] --> [API Security]\n[Identity Provider] --> [Single Sign-On]\n[Single Sign-On] --> [Multi-Factor Auth]\n[Encryption Service] --> [Key Management]\n[SIEM] --> [Threat Detection]\n@enduml",
            "tags": ["security", "enterprise", "protection"],
            "rating": 4.7,
            "usage_count": 4
        }
    ]
    
    # 템플릿에 공통 필드 추가
    for template in final_templates:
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
    data["templates"].extend(final_templates)
    data["metadata"]["total_templates"] = len(data["templates"])
    data["metadata"]["last_updated"] = current_time
    
    # 저장
    with open(template_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"🎉 최종 {len(final_templates)}개 템플릿이 추가되었습니다!")
    print(f"📊 총 템플릿 수: {data['metadata']['total_templates']}개")
    
    # 최종 통계
    by_type = {}
    by_category = {}
    featured_count = 0
    
    for template in data["templates"]:
        dtype = template["diagram_type"]
        category = template["category"]
        by_type[dtype] = by_type.get(dtype, 0) + 1
        by_category[category] = by_category.get(category, 0) + 1
        if template.get("is_featured"):
            featured_count += 1
    
    print("\n📈 최종 템플릿 통계:")
    print("다이어그램 타입별:")
    for dtype, count in sorted(by_type.items()):
        print(f"  - {dtype}: {count}개")
    
    print("\n카테고리별:")
    for category, count in sorted(by_category.items()):
        print(f"  - {category}: {count}개")
    
    print(f"\n⭐ 추천 템플릿: {featured_count}개")

if __name__ == "__main__":
    complete_templates()
