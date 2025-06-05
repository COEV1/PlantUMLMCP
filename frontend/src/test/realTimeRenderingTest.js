/**
 * 실시간 렌더링 기능 테스트 스크립트
 */

const testRealTimeRendering = async () => {
  console.log('🚀 실시간 렌더링 테스트 시작');
  
  // 1. 기본 시퀀스 다이어그램 테스트
  console.log('1️⃣ 기본 시퀀스 다이어그램 테스트');
  const sequenceCode = `@startuml
Alice -> Bob: Authentication Request
Bob --> Alice: Authentication Response
Alice -> Bob: Another authentication Request
Alice <-- Bob: Another authentication Response
@enduml`;
  
  // 2. 클래스 다이어그램 테스트
  console.log('2️⃣ 클래스 다이어그램 테스트');
  const classCode = `@startuml
class User {
  +String name
  +String email
  +login()
  +logout()
}

class UserManager {
  +createUser()
  +deleteUser()
}

User --> UserManager
@enduml`;
  
  // 3. 액티비티 다이어그램 테스트
  console.log('3️⃣ 액티비티 다이어그램 테스트');
  const activityCode = `@startuml
start
:User Action;
if (Condition?) then (yes)
  :Process A;
else (no)
  :Process B;
endif
:End Action;
stop
@enduml`;
  
  // 4. 에러 케이스 테스트
  console.log('4️⃣ 에러 케이스 테스트');
  const errorCode = `@startuml
Alice -> Bob: Test
// @enduml 태그 누락`;
  
  // 5. 점진적 타이핑 시뮬레이션
  console.log('5️⃣ 점진적 타이핑 시뮬레이션');
  const typingSteps = [
    '@startuml',
    '@startuml\nAlice',
    '@startuml\nAlice ->',
    '@startuml\nAlice -> Bob',
    '@startuml\nAlice -> Bob:',
    '@startuml\nAlice -> Bob: Hello',
    '@startuml\nAlice -> Bob: Hello World',
    '@startuml\nAlice -> Bob: Hello World\n@enduml'
  ];
  
  console.log('✅ 테스트 케이스 준비 완료');
  console.log(`
📋 테스트 시나리오:
1. 시퀀스 다이어그램 → 클래스 다이어그램 전환
2. 액티비티 다이어그램 렌더링
3. 문법 오류 처리
4. 점진적 타이핑 (디바운싱 확인)
5. 자동/수동 렌더링 모드 전환
6. 다양한 형식 다운로드

🔧 테스트 방법:
- 브라우저 개발자 도구에서 Network 탭 확인
- 500ms 디바운싱 동작 확인
- 렌더링 시간 측정
- 에러 처리 확인
  `);
  
  return {
    sequenceCode,
    classCode,
    activityCode,
    errorCode,
    typingSteps
  };
};

// 성능 테스트 함수
const performanceTest = () => {
  const startTime = performance.now();
  let renderCount = 0;
  
  const measureRender = () => {
    renderCount++;
    const currentTime = performance.now();
    const elapsed = currentTime - startTime;
    
    console.log(`📊 렌더링 #${renderCount}: ${elapsed.toFixed(2)}ms`);
    
    if (renderCount >= 10) {
      console.log(`🏁 평균 렌더링 시간: ${(elapsed / renderCount).toFixed(2)}ms`);
    }
  };
  
  return measureRender;
};

// 브라우저에서 실행 가능한 테스트 도구
if (typeof window !== 'undefined') {
  window.plantUMLTestUtils = {
    testRealTimeRendering,
    performanceTest,
    
    // 편의 함수들
    setSequenceDiagram: () => {
      const event = new CustomEvent('setTestCode', {
        detail: `@startuml
Alice -> Bob: Authentication Request
Bob --> Alice: Authentication Response
@enduml`
      });
      window.dispatchEvent(event);
    },
    
    setClassDiagram: () => {
      const event = new CustomEvent('setTestCode', {
        detail: `@startuml
class User {
  +String name
  +String email
  +login()
}
@enduml`
      });
      window.dispatchEvent(event);
    },
    
    setErrorCode: () => {
      const event = new CustomEvent('setTestCode', {
        detail: `@startuml
Alice -> Bob: Test
// @enduml 누락`
      });
      window.dispatchEvent(event);
    }
  };
  
  console.log('🛠️ PlantUML 테스트 유틸리티가 window.plantUMLTestUtils에 로드되었습니다.');
  console.log('사용법: window.plantUMLTestUtils.testRealTimeRendering()');
}

export default {
  testRealTimeRendering,
  performanceTest
};
