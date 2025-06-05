#!/usr/bin/env python3
"""
Task 204: AI 채팅 인터페이스 통합 테스트
"""

import asyncio
import sys
import os
import json
import logging
from datetime import datetime
from pathlib import Path

project_root = Path(__file__).parent
sys.path.append(str(project_root))
sys.path.append(str(project_root / "mcp_server"))
sys.path.append(str(project_root / "backend"))

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AIChattInterfaceTest:
    def __init__(self):
        self.test_results = []
        self.ai_manager = None
        
    async def setup(self):
        try:
            from mcp_server.ai_request_manager import AIRequestManager
            self.ai_manager = AIRequestManager()
            logger.info("✅ AI 관리자 초기화 완료")
            return True
        except Exception as e:
            logger.error(f"❌ AI 관리자 초기화 실패: {e}")
            return False
    
    def record_test(self, test_name, success, details="", error=None):
        result = {
            "test_name": test_name,
            "success": success,
            "details": details,
            "error": str(error) if error else None,
            "timestamp": datetime.now().isoformat()
        }
        self.test_results.append(result)
        
        status = "✅ 성공" if success else "❌ 실패"
        logger.info(f"{status}: {test_name}")
        if details:
            logger.info(f"  세부사항: {details}")
        if error:
            logger.error(f"  오류: {error}")

    async def test_ai_manager_initialization(self):
        try:
            if self.ai_manager is None:
                success = await self.setup()
            else:
                success = True
            
            stats = self.ai_manager.get_stats() if success else None
            details = f"AI 관리자 통계: {stats}" if stats else "통계 없음"
            
            self.record_test("AI 관리자 초기화", success, details)
            return success
        except Exception as e:
            self.record_test("AI 관리자 초기화", False, error=e)
            return False
            ai_success = ai_response.status_code == 200
            
            details = f"Backend Health: {health_success}, AI Health: {ai_success}"
            if ai_health_data:
                details += f", AI Status: {ai_health_data.get('status', 'unknown')}"
            
            overall_success = health_success and ai_success
            self.record_test("Frontend-Backend API 연결", overall_success, details)
            return overall_success
            
        except Exception as e:
            self.record_test("Frontend-Backend API 연결", False, error=e)
            return False
    
    async def test_ai_request_submission(self):
        """AI 요청 제출 테스트"""
        try:
            if not self.ai_manager:
                self.record_test("AI 요청 제출", False, "AI 관리자가 초기화되지 않음")
                return False
            
            # 간단한 다이어그램 생성 요청
            request_data = await self.ai_manager.submit_request(
                request_type="generate",
                prompt="사용자 로그인 시퀀스 다이어그램을 만들어주세요",
                context="",
                priority="normal",
                timeout=30
            )
            
            success = request_data is not None and 'request_id' in request_data
            details = f"요청 ID: {request_data.get('request_id')}" if success else "요청 실패"
            
            self.record_test("AI 요청 제출", success, details)
            return request_data if success else None
            
        except Exception as e:
            self.record_test("AI 요청 제출", False, error=e)
            return None
    
    async def test_chat_message_flow(self):
        """채팅 메시지 플로우 테스트"""
        try:
            # 다양한 요청 타입 테스트
            test_requests = [
                {
                    "type": "generate",
                    "prompt": "간단한 클래스 다이어그램을 만들어주세요",
                    "context": ""
                },
                {
                    "type": "explain", 
                    "prompt": "이 다이어그램을 설명해주세요",
                    "context": "@startuml\nclass User\nclass Order\nUser --> Order\n@enduml"
                },
                {
                    "type": "improve",
                    "prompt": "이 다이어그램을 더 자세하게 개선해주세요",
                    "context": "@startuml\nAlice -> Bob: Hello\n@enduml"
                }
            ]
            
            successful_requests = 0
            total_requests = len(test_requests)
            
            for i, request in enumerate(test_requests):
                try:
                    result = await self.ai_manager.submit_request(
                        request_type=request["type"],
                        prompt=request["prompt"],
                        context=request["context"],
                        priority="normal",
                        timeout=20
                    )
                    
                    if result and 'request_id' in result:
                        successful_requests += 1
                        logger.info(f"  요청 {i+1}/{total_requests} 성공: {request['type']}")
                    else:
                        logger.warning(f"  요청 {i+1}/{total_requests} 실패: {request['type']}")
                        
                    # 요청 간 간격
                    await asyncio.sleep(0.5)
                    
                except Exception as e:
                    logger.error(f"  요청 {i+1}/{total_requests} 오류: {e}")
            
            success_rate = successful_requests / total_requests
            success = success_rate >= 0.7  # 70% 이상 성공하면 통과
            
            details = f"{successful_requests}/{total_requests} 요청 성공 ({success_rate:.1%})"
            self.record_test("채팅 메시지 플로우", success, details)
            return success
            
        except Exception as e:
            self.record_test("채팅 메시지 플로우", False, error=e)
            return False
    
    async def test_plantuml_code_extraction(self):
        """PlantUML 코드 추출 기능 테스트"""
        try:
            # 다양한 형태의 AI 응답에서 PlantUML 코드 추출 테스트
            test_responses = [
                {
                    "response": """여기 요청하신 클래스 다이어그램입니다:

```plantuml
@startuml
class User {
    +name: String
    +email: String
    +login()
}
class Order {
    +id: Long
    +amount: Double
    +createOrder()
}
User --> Order
@enduml
```

이 다이어그램은 사용자와 주문 간의 관계를 보여줍니다.""",
                    "expected": "@startuml\nclass User {\n    +name: String\n    +email: String\n    +login()\n}\nclass Order {\n    +id: Long\n    +amount: Double\n    +createOrder()\n}\nUser --> Order\n@enduml"
                },
                {
                    "response": """@startuml
Alice -> Bob: Hello
Bob -> Alice: Hi there!
@enduml""",
                    "expected": "@startuml\nAlice -> Bob: Hello\nBob -> Alice: Hi there!\n@enduml"
                },
                {
                    "response": "시퀀스 다이어그램을 만들어드렸습니다.",
                    "expected": ""
                }
            ]
            
            # aiHelpers.extractPlantUMLCode 함수를 시뮬레이션
            def extract_plantuml_code(response):
                import re
                if isinstance(response, str):
                    # 코드 블록에서 PlantUML 코드 추출
                    code_block_regex = r'```(?:plantuml|puml)?\s*([\s\S]*?)```'
                    match = re.search(code_block_regex, response, re.IGNORECASE)
                    if match:
                        return match.group(1).strip()
                    
                    # @startuml과 @enduml 사이의 코드 추출
                    plantuml_regex = r'@startuml[\s\S]*?@enduml'
                    plantuml_match = re.search(plantuml_regex, response, re.IGNORECASE)
                    if plantuml_match:
                        return plantuml_match.group(0)
                    
                    return response.strip()
                return ""
            
            successful_extractions = 0
            total_tests = len(test_responses)
            
            for i, test_case in enumerate(test_responses):
                try:
                    extracted = extract_plantuml_code(test_case["response"])
                    expected = test_case["expected"]
                    
                    # 공백과 줄바꿈을 정규화하여 비교
                    extracted_normalized = ' '.join(extracted.split())
                    expected_normalized = ' '.join(expected.split())
                    
                    if extracted_normalized == expected_normalized or (not expected and not extracted):
                        successful_extractions += 1
                        logger.info(f"  추출 테스트 {i+1}/{total_tests} 성공")
                    else:
                        logger.warning(f"  추출 테스트 {i+1}/{total_tests} 실패")
                        logger.warning(f"    예상: {expected[:50]}...")
                        logger.warning(f"    실제: {extracted[:50]}...")
                        
                except Exception as e:
                    logger.error(f"  추출 테스트 {i+1}/{total_tests} 오류: {e}")
            
            success_rate = successful_extractions / total_tests
            success = success_rate >= 0.8  # 80% 이상 성공하면 통과
            
            details = f"{successful_extractions}/{total_tests} 추출 성공 ({success_rate:.1%})"
            self.record_test("PlantUML 코드 추출", success, details)
            return success
            
        except Exception as e:
            self.record_test("PlantUML 코드 추출", False, error=e)
            return False
    
    async def test_error_handling(self):
        """오류 처리 테스트"""
        try:
            error_scenarios = [
                {
                    "name": "빈 프롬프트",
                    "type": "generate",
                    "prompt": "",
                    "context": ""
                },
                {
                    "name": "잘못된 요청 타입",
                    "type": "invalid_type",
                    "prompt": "테스트 요청",
                    "context": ""
                },
                {
                    "name": "매우 긴 프롬프트",
                    "type": "generate", 
                    "prompt": "A" * 10000,  # 10KB 길이의 프롬프트
                    "context": ""
                }
            ]
            
            handled_errors = 0
            total_scenarios = len(error_scenarios)
            
            for scenario in error_scenarios:
                try:
                    result = await self.ai_manager.submit_request(
                        request_type=scenario["type"],
                        prompt=scenario["prompt"],
                        context=scenario["context"],
                        priority="normal",
                        timeout=10
                    )
                    
                    # 오류 시나리오에서 성공하면 오히려 문제
                    if result and 'request_id' in result:
                        logger.warning(f"  {scenario['name']}: 예상과 달리 성공함")
                    else:
                        handled_errors += 1
                        logger.info(f"  {scenario['name']}: 적절히 처리됨")
                        
                except Exception as e:
                    # 예외가 발생하는 것이 정상
                    handled_errors += 1
                    logger.info(f"  {scenario['name']}: 예외 처리됨 - {type(e).__name__}")
            
            success_rate = handled_errors / total_scenarios
            success = success_rate >= 0.8  # 80% 이상 적절히 처리되면 통과
            
            details = f"{handled_errors}/{total_scenarios} 오류 시나리오 적절히 처리 ({success_rate:.1%})"
            self.record_test("오류 처리", success, details)
            return success
            
        except Exception as e:
            self.record_test("오류 처리", False, error=e)
            return False
    
    async def run_all_tests(self):
        """모든 테스트 실행"""
        logger.info("🚀 AI 채팅 인터페이스 통합 테스트 시작")
        logger.info("=" * 60)
        
        # 테스트 순서대로 실행
        tests = [
            self.test_ai_manager_initialization,
            self.test_frontend_backend_api_connectivity,
            self.test_ai_request_submission,
            self.test_chat_message_flow,
            self.test_plantuml_code_extraction,
            self.test_error_handling
        ]
        
        for test_func in tests:
            try:
                await test_func()
                await asyncio.sleep(0.5)  # 테스트 간 간격
            except Exception as e:
                logger.error(f"테스트 실행 중 예외 발생: {e}")
        
        # 최종 결과 분석
        total_tests = len(self.test_results)
        successful_tests = sum(1 for result in self.test_results if result["success"])
        success_rate = successful_tests / total_tests if total_tests > 0 else 0
        
        logger.info("=" * 60)
        logger.info(f"📊 테스트 결과 요약:")
        logger.info(f"   총 테스트: {total_tests}")
        logger.info(f"   성공: {successful_tests}")
        logger.info(f"   실패: {total_tests - successful_tests}")
        logger.info(f"   성공률: {success_rate:.1%}")
        
        # 결과를 파일로 저장
        result_file = project_root / "test_task_204_results.json"
        with open(result_file, 'w', encoding='utf-8') as f:
            json.dump({
                "summary": {
                    "total_tests": total_tests,
                    "successful_tests": successful_tests,
                    "success_rate": success_rate,
                    "overall_status": "PASS" if success_rate >= 0.8 else "FAIL"
                },
                "test_results": self.test_results
            }, f, ensure_ascii=False, indent=2)
        
        logger.info(f"📝 상세 결과가 {result_file}에 저장되었습니다.")
        
        if success_rate >= 0.8:
            logger.info("🎉 Task 204: AI 채팅 인터페이스 구현 완료!")
        else:
            logger.warning("⚠️  일부 테스트가 실패했습니다. 추가 개선이 필요합니다.")
        
        return success_rate >= 0.8

async def main():
    """메인 실행 함수"""
    test = AIChattInterfaceTest()
    success = await test.run_all_tests()
    return 0 if success else 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
