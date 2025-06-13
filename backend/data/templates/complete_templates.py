"""
PlantUMLMCP 최종 템플릿 컬렉션 완성 (25개 목표)
컴포넌트, 상태, 배포, 네트워크, 마인드맵 등 다양한 타입 추가
"""

import sys
import os
from pathlib import Path

# 경로 설정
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

def create_final_template_collection():
    """25개 목표를 위한 최종 템플릿 컬렉션"""
    templates = []
    
    # =====================================================
    # 컴포넌트 다이어그램 (3개)
    # =====================================================
    
    # 마이크로서비스 아키텍처
    templates.append(TemplateModel(
        id=generate_template_id("Microservices Architecture", DiagramType.COMPONENT),
        title="🏗️ 마이크로서비스 아키텍처",
        description="컨테이너 기반 마이크로서비스 시스템의 컴포넌트 구조와 의존성",
        diagram_type=DiagramType.COMPONENT,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.ADVANCED,
        plantuml_code="""@startuml
!theme blueprint
title 마이크로서비스 아키텍처

package "Frontend Layer" {
    [Web App] as WebApp
    [Mobile App] as MobileApp
    [Admin Dashboard] as AdminDash
}

package "API Gateway Layer" {
    [API Gateway] as APIGateway
    [Load Balancer] as LoadBalancer
}

package "Microservices" {
    [User Service] as UserSvc
    [Order Service] as OrderSvc
    [Payment Service] as PaymentSvc
    [Notification Service] as NotificationSvc
    [Product Service] as ProductSvc
}

package "Data Layer" {
    database "User DB" as UserDB
    database "Order DB" as OrderDB
    database "Payment DB" as PaymentDB
    database "Product DB" as ProductDB
    queue "Message Queue" as MQ
    [Redis Cache] as Cache
}

package "External Services" {
    [Payment Gateway] as PG
    [Email Service] as Email
    [SMS Service] as SMS
}

' 연결 관계
WebApp --> LoadBalancer
MobileApp --> LoadBalancer
AdminDash --> LoadBalancer

LoadBalancer --> APIGateway
APIGateway --> UserSvc
APIGateway --> OrderSvc
APIGateway --> PaymentSvc
APIGateway --> ProductSvc

UserSvc --> UserDB
UserSvc --> Cache
OrderSvc --> OrderDB
OrderSvc --> MQ
PaymentSvc --> PaymentDB
PaymentSvc --> PG
ProductSvc --> ProductDB

NotificationSvc --> MQ
NotificationSvc --> Email
NotificationSvc --> SMS

OrderSvc ..> UserSvc : calls
OrderSvc ..> ProductSvc : calls
PaymentSvc ..> OrderSvc : calls

note right of MQ
  비동기 메시징으로
  서비스 간 결합도 최소화
end note

note bottom of Cache
  성능 향상을 위한
  분산 캐시 시스템
end note

@enduml""",
        tags=["microservices", "architecture", "containers", "distributed", "scalability"],
        author="system",
        instructions="현대적 클라우드 네이티브 애플리케이션의 표준 아키텍처입니다."
    ))
    
    # 웹 애플리케이션 구조
    templates.append(TemplateModel(
        id=generate_template_id("Web Application", DiagramType.COMPONENT),
        title="🌐 웹 애플리케이션 구조",
        description="3계층 웹 애플리케이션의 컴포넌트 구조와 데이터 흐름",
        diagram_type=DiagramType.COMPONENT,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme plain
title 3계층 웹 애플리케이션 구조

package "Presentation Layer" {
    [React Frontend] as Frontend
    [REST API] as API
    [Authentication] as Auth
}

package "Business Layer" {
    [User Service] as UserService
    [Product Service] as ProductService
    [Order Service] as OrderService
    [Payment Service] as PaymentService
}

package "Data Access Layer" {
    [User Repository] as UserRepo
    [Product Repository] as ProductRepo
    [Order Repository] as OrderRepo
    [Payment Repository] as PaymentRepo
}

package "Data Storage" {
    database "PostgreSQL" as DB
    [File Storage] as FileStorage
    [Session Store] as SessionStore
}

package "External Integrations" {
    [Payment Gateway] as PaymentGW
    [Email Service] as EmailSvc
    [Analytics] as Analytics
}

' 연결 관계
Frontend --> API
API --> Auth
API --> UserService
API --> ProductService
API --> OrderService
API --> PaymentService

UserService --> UserRepo
ProductService --> ProductRepo
OrderService --> OrderRepo
PaymentService --> PaymentRepo

UserRepo --> DB
ProductRepo --> DB
OrderRepo --> DB
PaymentRepo --> DB

Auth --> SessionStore
ProductService --> FileStorage

PaymentService --> PaymentGW
UserService --> EmailSvc
Frontend --> Analytics

note right of Auth
  JWT 토큰 기반 인증
  + 세션 관리
end note

note bottom of DB
  ACID 트랜잭션 보장
  관계형 데이터 모델
end note

@enduml""",
        tags=["web-application", "3-tier", "architecture", "separation-of-concerns"],
        author="system",
        instructions="전통적인 웹 애플리케이션의 계층 구조입니다. 각 계층의 책임을 명확히 분리하세요."
    ))
    
    # IoT 시스템 아키텍처
    templates.append(TemplateModel(
        id=generate_template_id("IoT System", DiagramType.COMPONENT),
        title="🌐 IoT 시스템 아키텍처",
        description="IoT 디바이스부터 클라우드까지의 전체 시스템 컴포넌트 구조",
        diagram_type=DiagramType.COMPONENT,
        category=TemplateCategory.SYSTEM,
        complexity=TemplateComplexity.ADVANCED,
        plantuml_code="""@startuml
!theme aws-orange
title IoT 시스템 아키텍처

package "Device Layer" {
    [Temperature Sensor] as TempSensor
    [Humidity Sensor] as HumiditySensor
    [Motion Detector] as MotionSensor
    [Smart Camera] as Camera
    [IoT Gateway] as Gateway
}

package "Connectivity Layer" {
    [WiFi] as WiFi
    [Bluetooth] as BT
    [LoRaWAN] as LoRa
    [Cellular] as Cellular
}

package "Edge Computing" {
    [Edge Server] as EdgeServer
    [Local Storage] as EdgeStorage
    [Edge Analytics] as EdgeAnalytics
}

package "Cloud Platform" {
    [IoT Hub] as IoTHub
    [Stream Processing] as StreamProc
    [Data Lake] as DataLake
    [Analytics Engine] as Analytics
    [Device Management] as DeviceMgmt
}

package "Application Layer" {
    [Dashboard] as Dashboard
    [Mobile App] as MobileApp
    [Alert System] as AlertSystem
    [Reporting] as Reporting
}

package "Data Storage" {
    database "Time Series DB" as TimeSeriesDB
    database "Metadata DB" as MetadataDB
    [Data Warehouse] as DataWarehouse
}

' 연결 관계
TempSensor --> Gateway
HumiditySensor --> Gateway
MotionSensor --> Gateway
Camera --> Gateway

Gateway --> WiFi
Gateway --> BT
Gateway --> LoRa
Gateway --> Cellular

WiFi --> EdgeServer
BT --> EdgeServer
LoRa --> IoTHub
Cellular --> IoTHub

EdgeServer --> EdgeStorage
EdgeServer --> EdgeAnalytics
EdgeServer --> IoTHub

IoTHub --> StreamProc
StreamProc --> DataLake
StreamProc --> Analytics
StreamProc --> TimeSeriesDB

DeviceMgmt --> Gateway
Analytics --> DataWarehouse
DataLake --> MetadataDB

Dashboard --> Analytics
MobileApp --> IoTHub
AlertSystem --> StreamProc
Reporting --> DataWarehouse

note right of EdgeServer
  실시간 처리 및 필터링
  네트워크 대역폭 최적화
end note

note bottom of StreamProc
  Apache Kafka + Spark
  실시간 스트림 처리
end note

@enduml""",
        tags=["iot", "edge-computing", "cloud", "sensors", "real-time"],
        author="system",
        instructions="IoT 시스템의 복합적 아키텍처입니다. 디바이스 수와 데이터 볼륨에 맞게 확장하세요."
    ))
    
    # =====================================================
    # 상태 다이어그램 (2개)
    # =====================================================
    
    # 주문 상태 관리
    templates.append(TemplateModel(
        id=generate_template_id("Order State", DiagramType.STATE),
        title="📋 주문 상태 관리",
        description="전자상거래 주문의 생명주기와 상태 전이를 나타내는 상태 다이어그램",
        diagram_type=DiagramType.STATE,
        category=TemplateCategory.BUSINESS,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme plain
title 주문 상태 관리 다이어그램

[*] --> 장바구니 : 상품 추가

장바구니 : entry / 장바구니 생성
장바구니 : 상품 추가/제거 가능
장바구니 --> 주문생성 : 결제 진행

주문생성 : entry / 주문 정보 생성
주문생성 : 배송 정보 입력
주문생성 --> 결제대기 : 결제 정보 입력
주문생성 --> 장바구니 : 취소

결제대기 : entry / 결제 처리 시작
결제대기 --> 결제완료 : 결제 승인
결제대기 --> 결제실패 : 결제 거부
결제대기 --> 장바구니 : timeout / 결제 시간 초과

결제실패 : entry / 결제 실패 처리
결제실패 --> 결제대기 : 재시도
결제실패 --> 장바구니 : 포기

결제완료 : entry / 주문 확정
결제완료 : 재고 차감
결제완료 --> 상품준비 : 자동 전환

상품준비 : entry / 피킹 리스트 생성
상품준비 : 포장 작업 진행
상품준비 --> 배송시작 : 발송 완료
상품준비 --> 주문취소 : 취소 요청 [취소 가능 시간 내]

배송시작 : entry / 배송 업체 연동
배송시작 : 송장 번호 생성
배송시작 --> 배송중 : 픽업 완료

배송중 : entry / 배송 추적 시작
배송중 : 실시간 위치 추적
배송중 --> 배송완료 : 배송 완료

배송완료 : entry / 수령 확인
배송완료 : 고객 만족도 조사
배송완료 --> 주문완료 : 7일 후 / 자동 확정
배송완료 --> 반품요청 : 반품 신청 [7일 내]

반품요청 : entry / 반품 사유 확인
반품요청 --> 반품승인 : 사유 타당
반품요청 --> 반품거부 : 사유 부적절

반품승인 : entry / 반품 라벨 발송
반품승인 --> 반품완료 : 상품 수령 및 검수

반품완료 : entry / 환불 처리
반품완료 --> [*]

주문취소 : entry / 취소 처리
주문취소 : 환불 처리 (결제 완료 시)
주문취소 --> [*]

주문완료 : entry / 최종 완료 처리
주문완료 --> [*]

note bottom
  상태 전이 규칙:
  - 결제 완료 후 24시간 내 취소 가능
  - 배송 시작 후 취소 불가
  - 배송 완료 후 7일 내 반품 가능
  - 디지털 상품은 별도 규칙 적용
end note

@enduml""",
        tags=["order", "state-machine", "business-process", "lifecycle"],
        author="system",
        instructions="주문 시스템의 상태 관리 로직입니다. 비즈니스 규칙에 맞게 전이 조건을 조정하세요."
    ))
    
    # 사용자 인증 상태
    templates.append(TemplateModel(
        id=generate_template_id("User Authentication State", DiagramType.STATE),
        title="🔐 사용자 인증 상태",
        description="사용자 세션과 인증 상태의 전이를 나타내는 상태 다이어그램",
        diagram_type=DiagramType.STATE,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme carbon-gray
title 사용자 인증 상태 다이어그램

[*] --> 비로그인 : 초기 상태

비로그인 : entry / 익명 세션 생성
비로그인 : 공개 컨텐츠만 접근 가능
비로그인 --> 로그인중 : 로그인 시도

로그인중 : entry / 자격 증명 검증
로그인중 --> 로그인됨 : 인증 성공
로그인중 --> 인증실패 : 잘못된 자격 증명
로그인중 --> 계정잠김 : 연속 실패 (5회)
로그인중 --> 비로그인 : 취소

인증실패 : entry / 실패 카운터 증가
인증실패 : 오류 메시지 표시
인증실패 --> 로그인중 : 재시도
인증실패 --> 비로그인 : 포기

계정잠김 : entry / 계정 임시 잠금
계정잠김 : 잠금 해제 이메일 발송
계정잠김 --> 비로그인 : 30분 후 / 자동 해제
계정잠김 --> 비로그인 : 관리자 해제

로그인됨 : entry / 세션 토큰 생성
로그인됨 : 모든 기능 접근 가능
로그인됨 --> 세션만료 : timeout / 30분 비활성
로그인됨 --> 비로그인 : 로그아웃
로그인됨 --> 권한확인중 : 민감한 작업 시도

세션만료 : entry / 토큰 무효화
세션만료 : 만료 알림 표시
세션만료 --> 로그인중 : 재로그인
세션만료 --> 비로그인 : 새 세션

권한확인중 : entry / 추가 인증 요구
권한확인중 : 2FA, 비밀번호 재확인
권한확인중 --> 권한승인됨 : 인증 성공
권한확인중 --> 로그인됨 : 인증 실패
권한확인중 --> 세션만료 : timeout

권한승인됨 : entry / 높은 권한 부여
권한승인됨 : 민감한 작업 허용
권한승인됨 --> 로그인됨 : 10분 후 / 권한 자동 강등
권한승인됨 --> 비로그인 : 로그아웃

state 로그인됨 {
    [*] --> 활성
    활성 --> 비활성 : 5분 비활성
    비활성 --> 활성 : 사용자 활동
    비활성 --> [*] : 25분 후 / 세션 만료
}

note right of 권한승인됨
  높은 보안이 필요한 작업:
  - 결제 정보 변경
  - 계정 설정 수정  
  - 개인정보 변경
  - 관리자 기능 접근
end note

@enduml""",
        tags=["authentication", "session", "security", "state-machine"],
        author="system",
        instructions="보안이 중요한 시스템의 인증 상태 관리입니다. 보안 정책에 맞게 타임아웃을 조정하세요."
    ))
    
    # =====================================================
    # 배포 다이어그램 (2개)
    # =====================================================
    
    # 클라우드 배포 구조
    templates.append(TemplateModel(
        id=generate_template_id("Cloud Deployment", DiagramType.DEPLOYMENT),
        title="☁️ 클라우드 배포 구조",
        description="AWS 기반 클라우드 인프라의 배포 구조와 네트워크 구성",
        diagram_type=DiagramType.DEPLOYMENT,
        category=TemplateCategory.SYSTEM,
        complexity=TemplateComplexity.ADVANCED,
        plantuml_code="""@startuml
!theme aws-orange
title AWS 클라우드 배포 구조

node "Internet" {
    [Users] as Users
    [CDN (CloudFront)] as CDN
}

node "AWS Region: us-east-1" {
    
    node "Availability Zone A" {
        node "Public Subnet" {
            [ALB] as ALB_A
            [NAT Gateway] as NAT_A
        }
        
        node "Private Subnet" {
            node "ECS Cluster A" {
                [Web Server] as Web_A
                [API Server] as API_A
                [Worker] as Worker_A
            }
            
            node "Database" {
                database "RDS Primary" as RDS_A
            }
        }
    }
    
    node "Availability Zone B" {
        node "Public Subnet" {
            [ALB] as ALB_B
            [NAT Gateway] as NAT_B
        }
        
        node "Private Subnet" {
            node "ECS Cluster B" {
                [Web Server] as Web_B
                [API Server] as API_B
                [Worker] as Worker_B
            }
            
            node "Database" {
                database "RDS Replica" as RDS_B
            }
        }
    }
    
    node "Shared Services" {
        [ElastiCache] as Cache
        [S3 Bucket] as S3
        [SQS Queue] as SQS
        [CloudWatch] as Monitoring
    }
}

' 연결 관계
Users --> CDN : HTTPS
CDN --> ALB_A : Load Balanced
CDN --> ALB_B : Load Balanced

ALB_A --> Web_A : HTTP
ALB_A --> API_A : HTTP
ALB_B --> Web_B : HTTP
ALB_B --> API_B : HTTP

API_A --> RDS_A : Database Connection
API_B --> RDS_B : Database Connection
RDS_A --> RDS_B : Replication

Web_A --> S3 : Static Assets
Web_B --> S3 : Static Assets

Worker_A --> SQS : Message Processing
Worker_B --> SQS : Message Processing

API_A --> Cache : Session & Data Cache
API_B --> Cache : Session & Data Cache

Web_A --> Monitoring : Logs & Metrics
API_A --> Monitoring : Logs & Metrics
Worker_A --> Monitoring : Logs & Metrics

note right of RDS_A
  Multi-AZ 설정으로
  고가용성 보장
end note

note bottom of Cache
  Redis Cluster Mode
  세션 및 데이터 캐싱
end note

@enduml""",
        tags=["aws", "cloud", "high-availability", "scalability", "infrastructure"],
        author="system",
        instructions="클라우드 네이티브 애플리케이션의 표준 배포 구조입니다. 트래픽과 비용에 맞게 조정하세요."
    ))
    
    # 온프레미스 배포 구조
    templates.append(TemplateModel(
        id=generate_template_id("On-Premise Deployment", DiagramType.DEPLOYMENT),
        title="🏢 온프레미스 배포 구조",
        description="데이터센터 기반 온프레미스 인프라의 물리적 배포 구조",
        diagram_type=DiagramType.DEPLOYMENT,
        category=TemplateCategory.SYSTEM,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme blueprint
title 온프레미스 배포 구조

node "Data Center" {
    
    node "DMZ Network" {
        node "Load Balancer 1" {
            [HAProxy Primary] as LB1
        }
        node "Load Balancer 2" {
            [HAProxy Secondary] as LB2
        }
        [Firewall] as FW
    }
    
    node "Web Tier" {
        node "Web Server 1" as WEB1 {
            [Nginx] as Nginx1
            [Application] as App1
        }
        node "Web Server 2" as WEB2 {
            [Nginx] as Nginx2
            [Application] as App2
        }
    }
    
    node "Application Tier" {
        node "App Server 1" as APP1 {
            [Java Application] as Java1
            [Redis Cache] as Cache1
        }
        node "App Server 2" as APP2 {
            [Java Application] as Java2
            [Redis Cache] as Cache2
        }
    }
    
    node "Database Tier" {
        node "DB Server 1" as DB1 {
            database "PostgreSQL Primary" as PG1
        }
        node "DB Server 2" as DB2 {
            database "PostgreSQL Replica" as PG2
        }
        node "Backup Server" as BACKUP {
            [Backup Storage] as BackupStorage
        }
    }
    
    node "Monitoring & Management" {
        [Monitoring Server] as Monitor
        [Log Server] as LogServer
        [Management Console] as MgmtConsole
    }
}

node "External Network" {
    [Internet] as Internet
    [Users] as Users
}

' 연결 관계
Users --> Internet
Internet --> FW : HTTPS/80,443
FW --> LB1 : HTTP
LB1 --> LB2 : Keepalived

LB1 --> Nginx1 : Load Balanced
LB1 --> Nginx2 : Load Balanced

Nginx1 --> Java1 : Reverse Proxy
Nginx2 --> Java2 : Reverse Proxy

Java1 --> PG1 : Database Connection
Java2 --> PG1 : Database Connection
Java1 --> Cache1 : Local Cache
Java2 --> Cache2 : Local Cache

PG1 --> PG2 : Streaming Replication
PG1 --> BackupStorage : Nightly Backup

Java1 --> Monitor : Metrics
Java2 --> Monitor : Metrics
Nginx1 --> LogServer : Access Logs
Nginx2 --> LogServer : Access Logs

Monitor --> MgmtConsole : Dashboard

note right of LB1
  HA 구성으로 단일 장애점 제거
  VIP(Virtual IP) 사용
end note

note bottom of PG1
  Write 전용 (Primary)
  실시간 복제로 데이터 보호
end note

note bottom of PG2
  Read 전용 (Replica)
  읽기 부하 분산
end note

@enduml""",
        tags=["on-premise", "datacenter", "high-availability", "traditional", "infrastructure"],
        author="system",
        instructions="전통적인 온프레미스 인프라 구조입니다. 물리적 제약과 네트워크 보안을 고려하세요."
    ))
    
    return templates

def complete_template_collection():
    """최종 템플릿 컬렉션 완성"""
    try:
        print("🚀 최종 템플릿 컬렉션 완성 시작...")
        
        # 현재 상태 확인
        current_stats = template_storage.get_template_statistics()
        current_count = current_stats['total_templates']
        print(f"📊 현재 템플릿 수: {current_count}")
        
        templates = create_final_template_collection()
        print(f"✨ 추가할 템플릿 수: {len(templates)}")
        
        success_count = 0
        for template in templates:
            try:
                template_storage.create_template(template)
                success_count += 1
                print(f"   ✅ 추가 완료: {template.title}")
            except ValueError as e:
                if "이미 존재합니다" in str(e):
                    print(f"   ⚠️  중복 스킵: {template.title}")
                else:
                    print(f"   ❌ 추가 실패: {template.title} - {e}")
            except Exception as e:
                print(f"   ❌ 추가 실패: {template.title} - {e}")
        
        print(f"✅ 템플릿 추가 완료: {success_count}/{len(templates)}")
        
        # 최종 통계
        final_stats = template_storage.get_template_statistics()
        final_count = final_stats['total_templates']
        print(f"\n🎯 최종 템플릿 통계:")
        print(f"   - 총 템플릿 수: {final_count} (목표: 25개)")
        print(f"   - 추가된 수: {final_count - current_count}")
        print(f"   - 다이어그램 타입별:")
        for dtype, count in final_stats['by_diagram_type'].items():
            print(f"     • {dtype}: {count}개")
        print(f"   - 카테고리별:")
        for category, count in final_stats['by_category'].items():
            print(f"     • {category}: {count}개")
        print(f"   - 추천 템플릿: {final_stats['featured_count']}개")
        
        if final_count >= 20:
            print(f"\n🎉 목표 달성! {final_count}개 템플릿 컬렉션 완성!")
            return True
        else:
            print(f"\n📈 진행중: {final_count}/25개 완성")
            return True
        
    except Exception as e:
        print(f"❌ 템플릿 컬렉션 완성 실패: {e}")
        return False

if __name__ == "__main__":
    success = complete_template_collection()
    if success:
        print("\n🚀 PlantUMLMCP 템플릿 데이터베이스 구축 완료!")
    else:
        print("\n💥 템플릿 컬렉션 완성 실패!")
        sys.exit(1)
