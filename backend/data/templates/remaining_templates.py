"""
PlantUMLMCP 나머지 템플릿 컬렉션 (Part 2)
클래스, 유스케이스, 액티비티, 컴포넌트, 기타 다이어그램 타입별 템플릿
"""

from datetime import datetime
from backend.models.template import (
    TemplateModel,
    DiagramType,
    TemplateCategory,
    TemplateComplexity,
    generate_template_id
)

def create_remaining_templates():
    """나머지 20개 템플릿 생성 (Part 2)"""
    templates = []
    
    # =====================================================
    # 3. 유스케이스 다이어그램 (Use Case Diagrams) - 3개
    # =====================================================
    
    # 3-1. 전자상거래 시스템
    templates.append(TemplateModel(
        id=generate_template_id("E-commerce System", DiagramType.USECASE),
        title="🛒 전자상거래 시스템 유스케이스",
        description="온라인 쇼핑몰의 핵심 기능과 사용자 역할을 정의하는 포괄적 유스케이스 다이어그램",
        diagram_type=DiagramType.USECASE,
        category=TemplateCategory.BUSINESS,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme blueprint
title 전자상거래 시스템 유스케이스
left to right direction

!define CUSTOMER_COLOR #E3F2FD
!define ADMIN_COLOR #FFF3E0
!define SYSTEM_COLOR #E8F5E8

' 액터 정의
actor "👤 고객" as Customer <<CUSTOMER_COLOR>>
actor "👑 관리자" as Admin <<ADMIN_COLOR>>
actor "🤖 외부 시스템" as External <<SYSTEM_COLOR>>
actor "💳 결제 게이트웨이" as PaymentGateway <<SYSTEM_COLOR>>
actor "📦 배송 업체" as ShippingCarrier <<SYSTEM_COLOR>>

rectangle "전자상거래 시스템" {
    ' 고객 관련 유스케이스
    package "고객 관리" {
        usecase "회원가입" as UC1
        usecase "로그인/로그아웃" as UC2
        usecase "프로필 관리" as UC3
        usecase "비밀번호 변경" as UC4
    }
    
    ' 상품 관련 유스케이스
    package "상품 카탈로그" {
        usecase "상품 검색" as UC5
        usecase "상품 상세 조회" as UC6
        usecase "상품 리뷰 작성" as UC7
        usecase "위시리스트 관리" as UC8
        usecase "상품 비교" as UC9
    }
    
    ' 주문 관련 유스케이스
    package "주문 처리" {
        usecase "장바구니 관리" as UC10
        usecase "주문 생성" as UC11
        usecase "결제 처리" as UC12
        usecase "주문 조회" as UC13
        usecase "주문 취소" as UC14
        usecase "반품/교환 요청" as UC15
    }
    
    ' 관리자 관련 유스케이스
    package "시스템 관리" {
        usecase "상품 관리" as UC16
        usecase "재고 관리" as UC17
        usecase "주문 관리" as UC18
        usecase "고객 관리" as UC19
        usecase "매출 분석" as UC20
        usecase "프로모션 관리" as UC21
    }
    
    ' 배송 관련 유스케이스
    package "배송 관리" {
        usecase "배송 조회" as UC22
        usecase "배송 상태 업데이트" as UC23
        usecase "배송비 계산" as UC24
    }
}

' 고객 관계
Customer --> UC1
Customer --> UC2
Customer --> UC3
Customer --> UC4
Customer --> UC5
Customer --> UC6
Customer --> UC7
Customer --> UC8
Customer --> UC9
Customer --> UC10
Customer --> UC11
Customer --> UC12
Customer --> UC13
Customer --> UC14
Customer --> UC15
Customer --> UC22

' 관리자 관계
Admin --> UC16
Admin --> UC17
Admin --> UC18
Admin --> UC19
Admin --> UC20
Admin --> UC21
Admin --> UC23

' 외부 시스템 관계
PaymentGateway --> UC12
ShippingCarrier --> UC23
ShippingCarrier --> UC24

' 확장 관계 (extends)
UC4 ..|> UC2 : <<extend>>
UC7 ..|> UC6 : <<extend>>
UC9 ..|> UC5 : <<extend>>
UC15 ..|> UC13 : <<extend>>

' 포함 관계 (includes)
UC11 ..> UC10 : <<include>>
UC12 ..> UC11 : <<include>>
UC14 ..> UC13 : <<include>>
UC15 ..> UC13 : <<include>>

note right of UC12
    결제 처리는 외부 PG사와
    연동하여 실시간 처리
end note

note bottom of UC20
    매출 분석은 실시간 대시보드와
    정기 리포트를 제공
end note

@enduml""",
        tags=["ecommerce", "business", "usecase", "online-shopping", "requirements"],
        author="system",
        variables={
            "actors_count": 5,
            "usecases_count": 24,
            "packages": ["customer", "catalog", "order", "admin", "shipping"]
        },
        instructions="전자상거래 시스템의 기능 요구사항을 파악하는 데 활용하세요. 액터와 유스케이스를 프로젝트에 맞게 조정 가능합니다."
    ))
    
    # 3-2. 은행 시스템
    templates.append(TemplateModel(
        id=generate_template_id("Banking System", DiagramType.USECASE),
        title="🏦 온라인 뱅킹 시스템",
        description="인터넷 뱅킹의 핵심 기능과 보안 요구사항을 포함한 유스케이스 다이어그램",
        diagram_type=DiagramType.USECASE,
        category=TemplateCategory.BUSINESS,
        complexity=TemplateComplexity.ADVANCED,
        plantuml_code="""@startuml
!theme aws-orange
title 온라인 뱅킹 시스템 유스케이스
left to right direction

!define CUSTOMER_COLOR #E3F2FD
!define ADMIN_COLOR #FFF3E0
!define SYSTEM_COLOR #FFEBEE

' 액터 정의
actor "👤 고객" as Customer <<CUSTOMER_COLOR>>
actor "👨‍💼 은행 직원" as BankEmployee <<ADMIN_COLOR>>
actor "🛡️ 보안 관리자" as SecurityAdmin <<ADMIN_COLOR>>
actor "🏛️ 중앙은행" as CentralBank <<SYSTEM_COLOR>>
actor "🏢 타행" as OtherBank <<SYSTEM_COLOR>>
actor "📱 모바일 디바이스" as MobileDevice <<SYSTEM_COLOR>>

rectangle "온라인 뱅킹 시스템" {
    ' 인증 및 보안
    package "인증 및 보안" {
        usecase "로그인" as UC1
        usecase "2단계 인증" as UC2
        usecase "생체 인증" as UC3
        usecase "보안카드 인증" as UC4
        usecase "세션 관리" as UC5
    }
    
    ' 계좌 관리
    package "계좌 관리" {
        usecase "계좌 조회" as UC6
        usecase "거래 내역 조회" as UC7
        usecase "잔액 조회" as UC8
        usecase "계좌 개설" as UC9
        usecase "계좌 해지" as UC10
        usecase "통장 재발급" as UC11
    }
    
    ' 이체 서비스
    package "이체 서비스" {
        usecase "계좌 이체" as UC12
        usecase "예약 이체" as UC13
        usecase "자동 이체" as UC14
        usecase "해외 송금" as UC15
        usecase "이체 한도 설정" as UC16
    }
    
    ' 금융 상품
    package "금융 상품" {
        usecase "예금 상품 조회" as UC17
        usecase "대출 신청" as UC18
        usecase "대출 조회" as UC19
        usecase "카드 신청" as UC20
        usecase "투자 상품 가입" as UC21
    }
    
    ' 고객 서비스
    package "고객 서비스" {
        usecase "1:1 문의" as UC22
        usecase "FAQ 조회" as UC23
        usecase "공지사항 확인" as UC24
        usecase "약정서 작성" as UC25
    }
    
    ' 관리 기능
    package "시스템 관리" {
        usecase "고객 관리" as UC26
        usecase "거래 모니터링" as UC27
        usecase "리스크 관리" as UC28
        usecase "감사 로그" as UC29
        usecase "시스템 설정" as UC30
    }
}

' 고객 관계
Customer --> UC1
Customer --> UC6
Customer --> UC7
Customer --> UC8
Customer --> UC9
Customer --> UC10
Customer --> UC11
Customer --> UC12
Customer --> UC13
Customer --> UC14
Customer --> UC15
Customer --> UC16
Customer --> UC17
Customer --> UC18
Customer --> UC19
Customer --> UC20
Customer --> UC21
Customer --> UC22
Customer --> UC23
Customer --> UC24

' 은행 직원 관계
BankEmployee --> UC9
BankEmployee --> UC10
BankEmployee --> UC18
BankEmployee --> UC19
BankEmployee --> UC22
BankEmployee --> UC25
BankEmployee --> UC26

' 보안 관리자 관계
SecurityAdmin --> UC27
SecurityAdmin --> UC28
SecurityAdmin --> UC29
SecurityAdmin --> UC30

' 외부 시스템 관계
CentralBank --> UC15
CentralBank --> UC27
OtherBank --> UC12
OtherBank --> UC15
MobileDevice --> UC3

' 확장 관계 (extends)
UC2 ..|> UC1 : <<extend>>
UC3 ..|> UC1 : <<extend>>
UC4 ..|> UC1 : <<extend>>
UC13 ..|> UC12 : <<extend>>
UC14 ..|> UC12 : <<extend>>

' 포함 관계 (includes)
UC12 ..> UC1 : <<include>>
UC15 ..> UC1 : <<include>>
UC18 ..> UC1 : <<include>>
UC20 ..> UC1 : <<include>>
UC21 ..> UC1 : <<include>>

' 일반화 관계
UC8 --|> UC6
UC7 --|> UC6

note right of UC1
    다중 인증 방식 지원:
    - 아이디/패스워드
    - OTP
    - 생체 인증
    - 보안카드
end note

note bottom of UC27
    실시간 거래 모니터링으로
    이상 거래 탐지 및 차단
end note

@enduml""",
        tags=["banking", "financial", "security", "authentication", "compliance"],
        author="system",
        variables={
            "security_level": "high",
            "compliance_required": True,
            "multi_factor_auth": True
        },
        instructions="금융 시스템의 보안 요구사항과 규제 준수를 고려한 설계입니다. 실제 구현 시 금융권 보안 가이드라인을 따르세요."
    ))
    
    # 3-3. 병원 관리 시스템
    templates.append(TemplateModel(
        id=generate_template_id("Hospital Management", DiagramType.USECASE),
        title="🏥 병원 관리 시스템",
        description="의료진, 환자, 관리자를 위한 종합적인 병원 관리 시스템 유스케이스",
        diagram_type=DiagramType.USECASE,
        category=TemplateCategory.BUSINESS,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme plain
title 병원 관리 시스템 유스케이스
left to right direction

!define PATIENT_COLOR #E8F5E8
!define DOCTOR_COLOR #E3F2FD
!define NURSE_COLOR #F3E5F5
!define ADMIN_COLOR #FFF3E0

' 액터 정의
actor "👤 환자" as Patient <<PATIENT_COLOR>>
actor "👨‍⚕️ 의사" as Doctor <<DOCTOR_COLOR>>
actor "👩‍⚕️ 간호사" as Nurse <<NURSE_COLOR>>
actor "👨‍💼 관리자" as Admin <<ADMIN_COLOR>>
actor "💊 약국" as Pharmacy
actor "🔬 검사실" as Laboratory

rectangle "병원 관리 시스템" {
    ' 환자 관리
    package "환자 관리" {
        usecase "환자 등록" as UC1
        usecase "환자 정보 조회" as UC2
        usecase "환자 정보 수정" as UC3
        usecase "보험 정보 관리" as UC4
    }
    
    ' 예약 관리
    package "예약 관리" {
        usecase "진료 예약" as UC5
        usecase "예약 조회" as UC6
        usecase "예약 변경" as UC7
        usecase "예약 취소" as UC8
        usecase "대기 목록 관리" as UC9
    }
    
    ' 진료 관리
    package "진료 관리" {
        usecase "진료 기록 작성" as UC10
        usecase "진료 기록 조회" as UC11
        usecase "처방전 작성" as UC12
        usecase "검사 요청" as UC13
        usecase "진단서 발급" as UC14
    }
    
    ' 검사 관리
    package "검사 관리" {
        usecase "검사 예약" as UC15
        usecase "검사 실시" as UC16
        usecase "검사 결과 입력" as UC17
        usecase "검사 결과 조회" as UC18
    }
    
    ' 처방 관리
    package "처방 관리" {
        usecase "처방전 조회" as UC19
        usecase "약물 조제" as UC20
        usecase "복용 지도" as UC21
        usecase "약물 재고 관리" as UC22
    }
    
    ' 입원 관리
    package "입원 관리" {
        usecase "입원 접수" as UC23
        usecase "병실 배정" as UC24
        usecase "입원 기록 관리" as UC25
        usecase "퇴원 처리" as UC26
    }
    
    ' 수납 관리
    package "수납 관리" {
        usecase "진료비 계산" as UC27
        usecase "수납 처리" as UC28
        usecase "보험 청구" as UC29
        usecase "영수증 발급" as UC30
    }
    
    ' 시스템 관리
    package "시스템 관리" {
        usecase "사용자 관리" as UC31
        usecase "권한 관리" as UC32
        usecase "백업 관리" as UC33
        usecase "통계 생성" as UC34
    }
}

' 환자 관계
Patient --> UC1
Patient --> UC2
Patient --> UC5
Patient --> UC6
Patient --> UC7
Patient --> UC8
Patient --> UC11
Patient --> UC18
Patient --> UC28

' 의사 관계
Doctor --> UC2
Doctor --> UC9
Doctor --> UC10
Doctor --> UC11
Doctor --> UC12
Doctor --> UC13
Doctor --> UC14
Doctor --> UC15
Doctor --> UC18
Doctor --> UC23
Doctor --> UC25
Doctor --> UC26

' 간호사 관계
Nurse --> UC2
Nurse --> UC3
Nurse --> UC9
Nurse --> UC11
Nurse --> UC16
Nurse --> UC17
Nurse --> UC24
Nurse --> UC25

' 관리자 관계
Admin --> UC31
Admin --> UC32
Admin --> UC33
Admin --> UC34
Admin --> UC22
Admin --> UC27
Admin --> UC29

' 외부 시스템
Pharmacy --> UC19
Pharmacy --> UC20
Pharmacy --> UC21
Laboratory --> UC16
Laboratory --> UC17

' 포함 관계 (includes)
UC5 ..> UC1 : <<include>>
UC10 ..> UC5 : <<include>>
UC12 ..> UC10 : <<include>>
UC13 ..> UC10 : <<include>>
UC14 ..> UC10 : <<include>>
UC20 ..> UC19 : <<include>>
UC23 ..> UC1 : <<include>>
UC27 ..> UC10 : <<include>>
UC28 ..> UC27 : <<include>>

' 확장 관계 (extends)
UC4 ..|> UC1 : <<extend>>
UC21 ..|> UC20 : <<extend>>
UC29 ..|> UC28 : <<extend>>
UC30 ..|> UC28 : <<extend>>

note right of UC10
    전자의무기록(EMR) 시스템
    - 진료 이력 관리
    - 의료진 간 정보 공유
    - 법적 기록 보관
end note

note bottom of UC29
    보험 청구 자동화
    - 심평원 연동
    - 실시간 청구 처리
    - 오류 검증 시스템
end note

@enduml""",
        tags=["healthcare", "hospital", "medical", "emr", "patient-management"],
        author="system",
        variables={
            "emr_integration": True,
            "insurance_support": True,
            "compliance": "HIPAA"
        },
        instructions="의료 시스템의 복잡한 워크플로우를 반영한 설계입니다. 개인정보보호법과 의료법 준수가 필수입니다."
    ))
    
    # =====================================================
    # 4. 액티비티 다이어그램 (Activity Diagrams) - 4개
    # =====================================================
    
    # 4-1. 소프트웨어 개발 프로세스
    templates.append(TemplateModel(
        id=generate_template_id("Software Development Process", DiagramType.ACTIVITY),
        title="💻 애자일 소프트웨어 개발 프로세스",
        description="스크럼 기반 애자일 개발 방법론의 전체 프로세스와 의사결정 분기점",
        diagram_type=DiagramType.ACTIVITY,
        category=TemplateCategory.PROJECT,
        complexity=TemplateComplexity.ADVANCED,
        plantuml_code="""@startuml
!theme carbon-gray
title 애자일 소프트웨어 개발 프로세스 (Scrum)

|제품 책임자|
start
:제품 백로그 생성;
:사용자 스토리 작성;
:우선순위 설정;

|스크럼 마스터|
:스프린트 계획 미팅 준비;

|개발팀|
:스프린트 계획 미팅 참여;
:스프린트 백로그 생성;
:작업 추정 (스토리 포인트);

fork
  :개발 작업 시작;
  :매일 스탠드업 미팅;
  
  repeat
    :개발 진행;
    :코드 리뷰;
    if (코드 품질 OK?) then (yes)
      :단위 테스트 작성;
      :통합 테스트;
      if (테스트 통과?) then (yes)
        :CI/CD 파이프라인 실행;
        if (빌드 성공?) then (yes)
          :스테이징 배포;
          :QA 테스트;
          if (QA 통과?) then (yes)
            :완료된 작업으로 표시;
          else (no)
            :버그 수정;
          endif
        else (no)
          :빌드 오류 수정;
        endif
      else (no)
        :테스트 오류 수정;
      endif
    else (no)
      :코드 개선;
    endif
  repeat while (스프린트 종료?) is (no)
  
fork again
  |제품 책임자|
  :스프린트 진행 모니터링;
  :백로그 우선순위 조정;
  
fork again  
  |스크럼 마스터|
  :팀 장애 요소 제거;
  :프로세스 개선;
end fork

:스프린트 리뷰 미팅;
note right
  - 개발된 기능 시연
  - 이해관계자 피드백 수집
  - 완료/미완료 작업 확인
end note

:스프린트 회고 미팅;
note right
  - Keep: 계속할 것
  - Stop: 중단할 것  
  - Start: 시작할 것
  - 액션 아이템 도출
end note

if (제품 출시 준비?) then (yes)
  |DevOps 팀|
  :프로덕션 배포 준비;
  :배포 스크립트 실행;
  :모니터링 설정;
  :프로덕션 배포;
  
  fork
    :성능 모니터링;
    :오류 모니터링;
  fork again
    :사용자 피드백 수집;
    :사용량 분석;
  end fork
  
  |제품 책임자|
  :출시 후 피드백 분석;
  :다음 스프린트 계획;
else (no)
  :다음 스프린트 계획;
endif

stop

@enduml""",
        tags=["agile", "scrum", "development", "process", "ci-cd", "devops"],
        author="system",
        variables={
            "sprint_duration": "2_weeks",
            "team_size": "5-9",
            "methodology": "scrum"
        },
        instructions="현대적 소프트웨어 개발의 표준 프로세스입니다. 팀 규모와 프로젝트 특성에 맞게 조정하세요."
    ))
    
    # 4-2. 주문 처리 워크플로우
    templates.append(TemplateModel(
        id=generate_template_id("Order Processing Workflow", DiagramType.ACTIVITY),
        title="📦 주문 처리 워크플로우",
        description="전자상거래에서 주문 접수부터 배송 완료까지의 전체 비즈니스 프로세스",
        diagram_type=DiagramType.ACTIVITY,
        category=TemplateCategory.BUSINESS,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme blueprint
title 주문 처리 워크플로우

|고객|
start
:상품 선택;
:장바구니 담기;
:결제 정보 입력;

|주문 시스템|
:주문 정보 검증;
if (재고 확인) then (충분)
  :재고 예약;
else (부족)
  :재고 부족 알림;
  stop
endif

:결제 처리 요청;

|결제 시스템|
if (결제 승인) then (성공)
  :결제 완료 처리;
else (실패)
  :결제 실패 처리;
  :재고 예약 해제;
  |고객|
  :결제 재시도 또는 취소;
  stop
endif

|주문 시스템|
:주문 확정;
:주문 확인 이메일 발송;

|재고 관리 시스템|
:재고 차감;
:재고 레벨 업데이트;

if (재고 부족 임계점?) then (yes)
  :재고 보충 알림;
endif

|주문 시스템|
:픽킹 리스트 생성;

|창고|
:상품 피킹;
:포장 작업;
:송장 번호 생성;

fork
  :배송 라벨 출력;
  :상품 발송;
fork again
  |주문 시스템|
  :배송 시작 알림;
  |고객|
  :배송 추적 정보 제공;
end fork

|배송업체|
:배송 중;

repeat
  :배송 상태 업데이트;
repeat while (배송 완료?) is (아니오)

:배송 완료;

|주문 시스템|
:배송 완료 알림;

|고객|
:상품 수령 확인;

if (반품/교환 요청?) then (있음)
  |반품 처리 시스템|
  :반품 승인 여부 확인;
  if (반품 승인) then (승인)
    :반품 라벨 발송;
    :반품 상품 수령;
    :검수 후 환불/교환 처리;
  else (거부)
    :반품 거부 알림;
  endif
else (없음)
  :주문 완료;
endif

|CRM 시스템|
:고객 만족도 조사;
:리뷰 작성 요청;

stop

note right of "결제 처리 요청"
  다양한 결제 수단 지원:
  - 신용카드
  - 계좌이체
  - 간편결제
  - 포인트/쿠폰
end note

note right of "상품 피킹"
  창고 관리 시스템(WMS) 연동:
  - 최적 경로 계산
  - 피킹 효율성 최대화
  - 실시간 재고 동기화
end note

@enduml""",
        tags=["order", "workflow", "ecommerce", "fulfillment", "logistics"],
        author="system",
        variables={
            "payment_methods": ["card", "bank", "digital_wallet"],
            "shipping_carriers": "multiple",
            "return_policy": "30_days"
        },
        instructions="전자상거래의 핵심 프로세스입니다. 비즈니스 규칙과 SLA에 맞게 타이밍을 조정하세요."
    ))
    
    return templates

# 템플릿 생성 실행
if __name__ == "__main__":
    templates = create_remaining_templates()
    print(f"생성된 템플릿 수: {len(templates)}")
    for template in templates:
        print(f"- {template.title} ({template.diagram_type.value})")
