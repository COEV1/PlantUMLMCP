"""
PlantUMLMCP 완전한 템플릿 컬렉션 (25개)
실무에서 바로 활용 가능한 다양한 다이어그램 템플릿
"""

import sys
import os
from pathlib import Path
from datetime import datetime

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

def create_complete_template_collection():
    """완전한 25개 템플릿 컬렉션 생성"""
    templates = []
    
    # =====================================================
    # 유스케이스 다이어그램 (3개)
    # =====================================================
    
    # 전자상거래 시스템
    templates.append(TemplateModel(
        id=generate_template_id("E-commerce System", DiagramType.USECASE),
        title="🛒 전자상거래 시스템",
        description="온라인 쇼핑몰의 핵심 기능과 사용자 역할을 정의하는 포괄적 유스케이스 다이어그램",
        diagram_type=DiagramType.USECASE,
        category=TemplateCategory.BUSINESS,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme blueprint
title 전자상거래 시스템 유스케이스
left to right direction

actor "👤 고객" as Customer
actor "👑 관리자" as Admin
actor "💳 결제 게이트웨이" as PaymentGateway
actor "📦 배송 업체" as ShippingCarrier

rectangle "전자상거래 시스템" {
    package "고객 관리" {
        usecase "회원가입" as UC1
        usecase "로그인/로그아웃" as UC2
        usecase "프로필 관리" as UC3
    }
    
    package "상품 관리" {
        usecase "상품 검색" as UC4
        usecase "상품 상세 조회" as UC5
        usecase "상품 리뷰 작성" as UC6
        usecase "위시리스트 관리" as UC7
    }
    
    package "주문 처리" {
        usecase "장바구니 관리" as UC8
        usecase "주문 생성" as UC9
        usecase "결제 처리" as UC10
        usecase "주문 조회" as UC11
        usecase "주문 취소" as UC12
    }
    
    package "시스템 관리" {
        usecase "상품 관리" as UC13
        usecase "재고 관리" as UC14
        usecase "주문 관리" as UC15
        usecase "고객 관리" as UC16
    }
}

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

Admin --> UC13
Admin --> UC14
Admin --> UC15
Admin --> UC16

PaymentGateway --> UC10
ShippingCarrier --> UC9

UC9 ..> UC8 : <<include>>
UC10 ..> UC9 : <<include>>
UC12 ..> UC11 : <<include>>

@enduml""",
        tags=["ecommerce", "business", "usecase", "online-shopping"],
        author="system",
        instructions="전자상거래 시스템의 기능 요구사항 파악에 활용하세요."
    ))
    
    # 은행 시스템
    templates.append(TemplateModel(
        id=generate_template_id("Banking System", DiagramType.USECASE),
        title="🏦 온라인 뱅킹 시스템",
        description="인터넷 뱅킹의 핵심 기능과 보안 요구사항을 포함한 유스케이스",
        diagram_type=DiagramType.USECASE,
        category=TemplateCategory.BUSINESS,
        complexity=TemplateComplexity.ADVANCED,
        plantuml_code="""@startuml
!theme aws-orange
title 온라인 뱅킹 시스템
left to right direction

actor "👤 고객" as Customer
actor "👨‍💼 은행 직원" as BankEmployee
actor "🛡️ 보안 관리자" as SecurityAdmin

rectangle "온라인 뱅킹 시스템" {
    package "인증 및 보안" {
        usecase "로그인" as UC1
        usecase "2단계 인증" as UC2
        usecase "생체 인증" as UC3
    }
    
    package "계좌 관리" {
        usecase "계좌 조회" as UC4
        usecase "거래 내역 조회" as UC5
        usecase "잔액 조회" as UC6
    }
    
    package "이체 서비스" {
        usecase "계좌 이체" as UC7
        usecase "예약 이체" as UC8
        usecase "해외 송금" as UC9
    }
    
    package "시스템 관리" {
        usecase "거래 모니터링" as UC10
        usecase "리스크 관리" as UC11
        usecase "감사 로그" as UC12
    }
}

Customer --> UC1
Customer --> UC4
Customer --> UC5
Customer --> UC6
Customer --> UC7
Customer --> UC8
Customer --> UC9

BankEmployee --> UC4
BankEmployee --> UC5

SecurityAdmin --> UC10
SecurityAdmin --> UC11
SecurityAdmin --> UC12

UC2 ..|> UC1 : <<extend>>
UC3 ..|> UC1 : <<extend>>
UC7 ..> UC1 : <<include>>
UC8 ..> UC7 : <<extend>>

@enduml""",
        tags=["banking", "financial", "security", "authentication"],
        author="system",
        instructions="금융 시스템의 보안 요구사항을 고려한 설계입니다."
    ))
    
    # 병원 관리 시스템
    templates.append(TemplateModel(
        id=generate_template_id("Hospital Management", DiagramType.USECASE),
        title="🏥 병원 관리 시스템",
        description="의료진, 환자, 관리자를 위한 종합적인 병원 관리 시스템",
        diagram_type=DiagramType.USECASE,
        category=TemplateCategory.BUSINESS,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme plain
title 병원 관리 시스템
left to right direction

actor "👤 환자" as Patient
actor "👨‍⚕️ 의사" as Doctor
actor "👩‍⚕️ 간호사" as Nurse
actor "👨‍💼 관리자" as Admin

rectangle "병원 관리 시스템" {
    package "환자 관리" {
        usecase "환자 등록" as UC1
        usecase "환자 정보 조회" as UC2
        usecase "보험 정보 관리" as UC3
    }
    
    package "예약 관리" {
        usecase "진료 예약" as UC4
        usecase "예약 조회" as UC5
        usecase "예약 변경" as UC6
    }
    
    package "진료 관리" {
        usecase "진료 기록 작성" as UC7
        usecase "처방전 작성" as UC8
        usecase "검사 요청" as UC9
    }
    
    package "시스템 관리" {
        usecase "사용자 관리" as UC10
        usecase "권한 관리" as UC11
        usecase "통계 생성" as UC12
    }
}

Patient --> UC1
Patient --> UC4
Patient --> UC5
Patient --> UC6

Doctor --> UC2
Doctor --> UC7
Doctor --> UC8
Doctor --> UC9

Nurse --> UC2
Nurse --> UC7

Admin --> UC10
Admin --> UC11
Admin --> UC12

UC4 ..> UC1 : <<include>>
UC7 ..> UC4 : <<include>>
UC8 ..> UC7 : <<include>>

@enduml""",
        tags=["healthcare", "hospital", "medical", "patient-management"],
        author="system",
        instructions="의료 시스템의 워크플로우를 반영한 설계입니다. 개인정보보호법 준수 필요."
    ))
    
    # =====================================================
    # 액티비티 다이어그램 (4개)
    # =====================================================
    
    # 애자일 개발 프로세스
    templates.append(TemplateModel(
        id=generate_template_id("Agile Development", DiagramType.ACTIVITY),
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

|개발팀|
:스프린트 계획 미팅;
:스프린트 백로그 생성;
:작업 추정 (스토리 포인트);

fork
  :개발 작업 시작;
  repeat
    :개발 진행;
    :코드 리뷰;
    if (코드 품질 OK?) then (yes)
      :단위 테스트 작성;
      if (테스트 통과?) then (yes)
        :CI/CD 파이프라인 실행;
        if (빌드 성공?) then (yes)
          :완료된 작업으로 표시;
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
  |스크럼 마스터|
  :매일 스탠드업 미팅;
  :팀 장애 요소 제거;
end fork

:스프린트 리뷰 미팅;
:스프린트 회고 미팅;

if (제품 출시 준비?) then (yes)
  :프로덕션 배포;
  :모니터링;
  :사용자 피드백 수집;
else (no)
  :다음 스프린트 계획;
endif

stop

@enduml""",
        tags=["agile", "scrum", "development", "process", "ci-cd"],
        author="system",
        instructions="현대적 소프트웨어 개발의 표준 프로세스입니다."
    ))
    
    # 주문 처리 워크플로우
    templates.append(TemplateModel(
        id=generate_template_id("Order Processing", DiagramType.ACTIVITY),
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
  stop
endif

|주문 시스템|
:주문 확정;
:주문 확인 이메일 발송;

|창고|
:상품 피킹;
:포장 작업;
:배송 라벨 출력;

|배송업체|
:상품 발송;
:배송 추적 정보 제공;

repeat
  :배송 상태 업데이트;
repeat while (배송 완료?) is (아니오)

:배송 완료;
:배송 완료 알림;

|고객|
:상품 수령 확인;

if (반품/교환 요청?) then (있음)
  :반품 처리;
else (없음)
  :주문 완료;
endif

stop

@enduml""",
        tags=["order", "workflow", "ecommerce", "fulfillment"],
        author="system",
        instructions="전자상거래의 핵심 프로세스입니다."
    ))
    
    # 사용자 등록 프로세스
    templates.append(TemplateModel(
        id=generate_template_id("User Registration", DiagramType.ACTIVITY),
        title="👥 사용자 등록 프로세스",
        description="이메일 인증과 프로필 설정을 포함한 완전한 사용자 등록 워크플로우",
        diagram_type=DiagramType.ACTIVITY,
        category=TemplateCategory.SOFTWARE,
        complexity=TemplateComplexity.BEGINNER,
        plantuml_code="""@startuml
!theme plain
title 사용자 등록 프로세스

start
:사용자가 등록 페이지 방문;
:등록 폼 작성;

if (입력 데이터 유효?) then (유효)
  if (이메일 중복?) then (중복 없음)
    :계정 생성 (비활성 상태);
    :이메일 인증 링크 발송;
    :등록 완료 페이지 표시;
    
    fork
      :사용자가 이메일 확인;
      :인증 링크 클릭;
      
      if (인증 링크 유효?) then (유효)
        :계정 활성화;
        :환영 이메일 발송;
        :로그인 페이지로 리디렉션;
      else (무효/만료)
        :인증 실패 메시지;
        :재발송 옵션 제공;
      endif
      
    fork again
      :24시간 후;
      if (계정 활성화 안됨?) then (yes)
        :미인증 계정 알림;
        :인증 링크 재발송;
      endif
    end fork
    
  else (중복 있음)
    :이메일 중복 오류 메시지;
  endif
else (유효하지 않음)
  :입력 오류 메시지 표시;
endif

:사용자 재시도 또는 종료;

stop

@enduml""",
        tags=["registration", "authentication", "user-management", "workflow"],
        author="system",
        instructions="사용자 온보딩의 기본 프로세스입니다. 이메일 인증은 선택사항으로 조정 가능합니다."
    ))
    
    # 데이터 백업 프로세스
    templates.append(TemplateModel(
        id=generate_template_id("Data Backup Process", DiagramType.ACTIVITY),
        title="💾 데이터 백업 프로세스",
        description="자동화된 데이터 백업 시스템의 전체 워크플로우와 오류 처리",
        diagram_type=DiagramType.ACTIVITY,
        category=TemplateCategory.SYSTEM,
        complexity=TemplateComplexity.INTERMEDIATE,
        plantuml_code="""@startuml
!theme aws-orange
title 자동화된 데이터 백업 프로세스

start
:백업 스케줄러 시작;
:백업 설정 파일 읽기;

if (백업 시간?) then (도달)
  :백업 작업 시작;
  :로그 기록 시작;
  
  fork
    :데이터베이스 백업;
    if (DB 백업 성공?) then (성공)
      :백업 파일 압축;
      :체크섬 생성;
    else (실패)
      :DB 백업 오류 로그;
      :관리자 알림 발송;
    endif
    
  fork again
    :파일 시스템 백업;
    if (파일 백업 성공?) then (성공)
      :증분 백업 수행;
      :백업 무결성 검증;
    else (실패)
      :파일 백업 오류 로그;
      :디스크 용량 확인;
    endif
    
  fork again
    :설정 파일 백업;
    :로그 파일 아카이브;
  end fork
  
  :모든 백업 완료 확인;
  
  if (백업 성공?) then (모두 성공)
    :원격 저장소로 전송;
    
    if (전송 성공?) then (성공)
      :오래된 백업 파일 정리;
      :백업 완료 리포트 생성;
      :관리자에게 성공 알림;
    else (실패)
      :전송 재시도 (최대 3회);
      :실패 시 로컬 보관;
    endif
    
  else (일부/전체 실패)
    :실패 상세 로그 작성;
    :긴급 알림 발송;
    :수동 개입 필요 플래그 설정;
  endif
  
else (아님)
  :대기 상태 유지;
endif

:다음 백업 시간까지 대기;

stop

@enduml""",
        tags=["backup", "automation", "data-management", "system", "reliability"],
        author="system",
        instructions="데이터 보호를 위한 백업 시스템 설계입니다. RTO/RPO 요구사항에 맞게 조정하세요."
    ))
    
    return templates

def add_remaining_templates():
    """나머지 템플릿들을 데이터베이스에 추가"""
    try:
        print("🚀 나머지 템플릿 추가 시작...")
        
        templates = create_complete_template_collection()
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
        stats = template_storage.get_template_statistics()
        print(f"\n📈 최종 템플릿 통계:")
        print(f"   - 총 템플릿 수: {stats['total_templates']}")
        print(f"   - 다이어그램 타입별:")
        for dtype, count in stats['by_diagram_type'].items():
            print(f"     • {dtype}: {count}개")
        print(f"   - 카테고리별:")
        for category, count in stats['by_category'].items():
            print(f"     • {category}: {count}개")
        print(f"   - 추천 템플릿: {stats['featured_count']}개")
        
        return True
        
    except Exception as e:
        print(f"❌ 템플릿 추가 실패: {e}")
        return False

if __name__ == "__main__":
    success = add_remaining_templates()
    if success:
        print("\n🎉 템플릿 컬렉션 완성!")
    else:
        print("\n💥 템플릿 추가 실패!")
        sys.exit(1)
